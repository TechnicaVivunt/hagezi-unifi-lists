# HaGeZi blocklists for UniFi

[HaGeZi’s DNS blocklists](https://github.com/hagezi/dns-blocklists), converted for UniFi Network Lists and checked daily.

**[Browse the lists →](../../tree/lists)**

## Quick start

1. Open the [`lists` branch](../../tree/lists). Its README shows every list, its size and its files.
2. Open the file you want, click **Raw** and copy the URL.
3. In UniFi Network, create a Network List with type **Domain** and a dynamic (external URL) source. Paste the URL.
4. Use the list as the destination in a firewall policy. Creating the list alone blocks nothing.

Dynamic Network Lists need UniFi Network 11.0.81 or newer.

## Which list should I use?

| Goal | List | Files |
|---|---|---|
| Scam and fake sites | `fake` | 1 |
| Pop-up ads | `popupads` | 1 |
| General ads and tracking | `pro.mini` | 2 |
| Threat intelligence | `tif.mini` | 2 |
| Encrypted DNS bypass | `doh` | 1 |

File counts are as of December 2026 and change as the lists grow. For what each list blocks, see [HaGeZi’s documentation](https://github.com/hagezi/dns-blocklists#readme).

Pick only one general tier (`light`, `multi`, `pro`, `pro.plus` or `ultimate`, including their `mini` versions).

## Limits and caveats

- **Size:** 100,000 entries per list and 500,000 across all lists. Larger lists are split into numbered files, and you need to add every part. If a list grows a new part, add that URL too.
- **This is not DNS blocking.** UniFi blocks the IP addresses that domains resolve to, so blocking one domain on a shared CDN can break unrelated sites. Devices should use the gateway as their DNS server.
- **Test first.** Try a policy on one device or VLAN before applying it to your whole network.
- **Allow lists:** `spam-tlds-allow` and `whitelist-referral` are intended for allow rules. Don’t block them.
- **Not identical to the source.** Entries UniFi may reject are removed, including punycode (`xn--`) domains. Whole-TLD rules can’t be converted.

## How it works

A GitHub Actions workflow checks out HaGeZi’s `wildcard/*-onlydomains.txt` files, strips comments and invalid entries, removes duplicates, splits large lists and, only if something changed, force-pushes the result to the `lists` branch. That branch keeps no history.

## Run your own

1. Fork this repo.
2. Enable workflows in the **Actions** tab.
3. Run **Update UniFi lists** manually once. After that it runs daily.

GitHub can disable scheduled workflows in public repos after 60 days without repository activity. If the lists stop updating, re-enable the workflow in the Actions tab.

## Credits and license

All blocklist data comes from [HaGeZi](https://github.com/hagezi/dns-blocklists) and is licensed under [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE). Please support the original project.

Report false positives to HaGeZi. Report conversion problems here.

This project is not affiliated with HaGeZi or Ubiquiti. It comes with no warranty.
