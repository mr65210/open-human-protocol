# Layer 2: Storage

Rule: **3 independent places, 2 kinds of media, 1 copy that needs no
recurring payment.** More is better. Independence means different companies,
countries and billing accounts.

## Tiers

| Tier | Lifetime idea | Examples | Note |
|---|---|---|---|
| Pay once, public, sealed | decades to centuries | Arweave, Internet Archive | Upload only the encrypted vault while alive |
| Locked cloud | while paid or prepaid | Backblaze B2 or AWS S3 with object lock, Proton Drive | Object lock stops deletion, even by you |
| Ordinary cloud | while the account lives | Google Drive, Dropbox, iCloud | Convenient, not enough on its own |
| Code hosting | long, public code is archived by Software Heritage | GitHub, GitLab, Codeberg | Good for the method and for a sealed vault, not for unsealed private data |
| Offline | 10 to 100 years | M-Disc, SSD or HDD with family, in another country | Refresh drives every 5 years |
| Paper | centuries | Printed volumes, deposit libraries | The oldest proven format |

## Things that fail silently

- Free plans that hit their storage limit.
- Accounts closed by inactivity after the owner's death.
- Scheduled jobs that stop when nobody touches a repository
  (e.g. GitHub disables scheduled workflows after 60 days without activity).
- Domains that expire. Prepay them as long as the registrar allows.
- Drives on one desk in one house.

## Health check

At least yearly, on every copy:

```bash
python3 tools/ohp.py verify /path/to/copy
```

Also restore one random entry end to end, including decryption.
