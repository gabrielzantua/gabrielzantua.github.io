---
title: "Building an Isolated Cybersecurity Homelab on NixOS"
date: 2026-12-14 00:00:00 +0800
categories: [Projects]
tags: [linux, networking, nixos, kvm, libvirt, homelab]
permalink: /posts/cybersecurity-homelab/
description: "A KVM and libvirt lab on NixOS with a Debian server, a Kali workstation, an isolated network, baseline snapshots and documented validation."
mermaid: true
---

I built an isolated virtualization lab on my NixOS desktop for later Linux and security exercises. It has a Debian 13 server and a Kali Linux workstation on a dedicated libvirt network. This article covers the design decisions, the problems I solved and what my tests do and do not show. The full step-by-step walkthrough, with commands and screenshots, is in the [GitHub repository](https://github.com/gabrielzantua/cybersecurity-homelab).

The project ends with provisioning, network validation, baseline snapshots and a tested restore. The security exercises that will run on the lab are documented separately.

## Goals

- Run two VMs with hardware acceleration and an unprivileged QEMU process.
- Keep lab traffic on its own network and test where that boundary holds.
- Keep the host configuration declarative, in one NixOS module.
- Verify install media before use.
- Return each VM to a clean state with snapshots.

## Design

```mermaid
flowchart LR
    subgraph Host["NixOS host (KVM, QEMU, libvirt)"]
        BR["Bridge virbr-lab01<br/>10.77.100.1/24"]
        DNS["dnsmasq: DHCP and DNS<br/>no upstream resolver"]
        FW["Host firewall: refuse new<br/>connections from the bridge<br/>except DHCP and DNS"]
        FWD["Forwarding disabled"]
    end
    D["lab01-target<br/>Debian 13"] --- BR
    K["lab01-kali<br/>Kali Linux"] --- BR
    BR --- DNS
    BR -->|"traffic to the host"| FW
    BR -.->|"no route"| X["Home LAN, VPN, internet"]
```

I chose libvirt's isolated network mode, which creates a bridge with DHCP and DNS but no route or NAT. An isolated network is not enough on its own, though. Guests can still reach services on the host through the bridge address, so I added a host firewall rule that refuses new connections from the bridge except DHCP and DNS. I also checked for the other usual leaks: IP forwarding, a DNS forwarder, a second network card and IPv6.

I put the libvirt, QEMU, firewall and group settings in one NixOS module, [`virtualization.nix`](https://github.com/gabrielzantua/cybersecurity-homelab/blob/main/infrastructure/nixos/virtualization.nix). It runs QEMU as an unprivileged user, restricts the bridge helper to the lab bridge and sets `onBoot = "ignore"` so libvirt does not restore guests at host boot. Per-VM autostart is a separate setting, and it is disabled on both VMs.

## Implementation

I verified the Debian ISO against its signed checksum list, using the signing key fingerprint from debian.org. I installed Debian over libvirt's temporary NAT network, because the installer needs a package mirror. I imported the official Kali image directly onto `lab01`, because it ships with a published default password that I changed on first login. I then moved Debian to `lab01`, stopped the NAT network and reset IPv4 forwarding.

![IPv4 forwarding changed from 0 to 1 when the NAT network started]({{ site.baseurl }}/assets/homelab/11-nat-forwarding-before-after.png)

Starting libvirt's NAT network set `net.ipv4.ip_forward` to 1 for the whole host, and libvirt did not set it back when the network stopped. I now record the value before and after, and I treat 0 as a precondition for the isolation tests. NAT served only the installation. I do not treat it as an isolation boundary: a NAT guest can still reach the host and any network the host can route to.

Both VMs use qcow2 disks in a directory pool. Debian has an 8 GiB virtual disk and Kali has 80.1 GiB. The Kali image was already using 15.5 GiB on a nearly full drive, so I moved it into the pool instead of copying it and tracked free space with `df -h /`.

## Validation

For every test that should fail, I ran a matching test that should succeed, and I wrote the expected result before running it. The complete matrix is in the repository. These are the results that matter most.

![Kali pinging Debian and connecting to its SSH port]({{ site.baseurl }}/assets/homelab/76-positive-kali.png)

The positive controls passed: the VMs reached each other, and the host reached Debian over SSH.

![Connections from Kali to the host time out]({{ site.baseurl }}/assets/homelab/x12-negative-host-services.png)

Connections from Kali to the host timed out. I used a throwaway listener on TCP 1750, a port the host's normal firewall already allows from other networks, so the timeout cannot be explained by the ordinary firewall. The host reached the same listener locally.

![Host firewall rules, libvirt reject rules, br_netfilter and forwarding settings]({{ site.baseurl }}/assets/homelab/x15b-forwarding-and-bridge-netfilter.png)

The firewall output shows the lab rules at the top of the chain, libvirt's reject rules for forwarding, `br_netfilter` not loaded and forwarding at 0.

![The lab DNS configuration and the order of the host firewall chains]({{ site.baseurl }}/assets/homelab/dns-firewall-config-orca.png)

The lab's dnsmasq has `no-resolv`, so it has no upstream resolver. It answered `10.77.100.89` for `lab01-target` and `REFUSED` for `debian.org`. The libvirt `LIBVIRT_INP` chain, which accepts DNS and DHCP from the bridge, comes before the NixOS firewall in `INPUT`. That explains why my own DHCP and DNS accept rules show zero matches.

![Pinging a documentation address through a temporary route gets no reply]({{ site.baseurl }}/assets/homelab/forwarding-enforcement-test-orca.png)

I also added a temporary route in Kali for one address. The ping received no reply, and I removed the route afterwards. This result is weaker than it looks. The address (`192.0.2.1`) is reserved for documentation, so no router would forward it anyway, and I did not capture packets to see where they stopped.

![Network state, firewall rules and connection checks after a host reboot]({{ site.baseurl }}/assets/homelab/reboot-persistence-orca.png)

After a host reboot, `lab01` stayed off until I started it, the firewall rules were still present and forwarding was still 0.

## Recovery

I took a `clean-baseline` snapshot of each VM. To test recovery, I created a file in Debian after the snapshot, restored the snapshot and checked that the file was gone. I repeated the test on Kali after saving its running state, so that I could return to my session afterwards.

![A file created after the snapshot is gone after the restore]({{ site.baseurl }}/assets/homelab/83-revert-test-file-gone.png)

Snapshots are not backups. They live in the same qcow2 file as the disk, and they keep old blocks, so the physical file can grow beyond the guest-visible capacity. Managed-save images are also extra data on the same filesystem: free space fell from 23 GB to 21 GB when I saved both running VMs before the reboot test.

## Problems and what they showed

- **Forwarding stayed on after NAT stopped.** This showed me that a "temporary" libvirt network changes host state that I have to restore and check myself.
- **A failed `nc` test printed nothing.** I added `echo "exit=$?"` to each test so that a negative result is visible evidence and not an empty terminal.
- **The Kali disk was much larger than planned.** Thin provisioning delays space use but does not remove it, so I planned around the data already written plus growth.
- **`pkexec` could not find a relative path.** `pkexec` starts in `/root`, so I used absolute paths.

The full list, with causes, resolutions and evidence, is in the repository's troubleshooting document.

## Limitations

- The negative tests ran from Kali only, over ICMP and four TCP ports. I did not test Debian to the host, UDP, or IPv6 traffic from a guest to the host.
- Several results describe a guest's routing table, not the host's behavior.
- The reboot test restored VMs from managed-save images. It was not a cold boot.
- I did not run `qemu-img check` on either disk, and I verified the Kali archive by its signed checksum, not the extracted disk.
- My results show that I observed no path out of the lab in these tests. They do not prove that none exists.

## Outcome

The lab is ready for exercises that need a Linux server target and a Kali workstation on a network with a tested boundary. The repository contains the NixOS module, the network definition, the validation matrix and the complete walkthrough, so that I or anyone else on NixOS can rebuild it.
