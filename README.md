# playwright-plus

Playwright Docker images with additional test and reporting tools.

## Image releases

An image tag such as `1.65.2-plus.1.0.0` identifies both the upstream Playwright
version and the Playwright Plus revision. Exact image tags are published once.
The compatibility tag `latest-1.65.2` follows validated Plus releases for that
specific upstream version.

The first Plus revision is `1.0.0`. To release it, create and push a signed
annotated tag from the verified `main` commit you want to ship:

```sh
git tag -s plus/v1.0.0 <verified-main-commit> -m "Playwright Plus 1.0.0"
git push origin refs/tags/plus/v1.0.0
```

A new Plus tag builds only the newest stable Playwright version available when
the tag was signed. The weekly release job takes that same signed Plus revision
and builds any newer stable Playwright releases that advance the upstream
version. A Plus bump starts again at the newest stable version. Existing older
image tags remain available for users who pinned them.

The Docker Release workflow validates each new image locally before publishing
its exact tag, verifies the published source revision, and confirms that the
compatibility alias resolves to the same digest. If a job stops after publishing
the exact tag, a scheduled or manual run can finish updating the alias.
