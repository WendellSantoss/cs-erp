# Releases and Packages

## Releases

Official versions are published from Git tags following SemVer:

- `v0.3.0`: development version currently identified in the project.
- `v0.4.0`: next planned version, subject to module implementation and validation.
- `v1.0.0`: first stable version, only after functional and operational validation.

To publish a version:

1. Update `VERSION` and `CHANGELOG.md`.
2. Create and push an annotated tag, for example: `git tag -a v0.3.0 -m "CS-ERP v0.3.0"`.
3. Push the tag: `git push origin v0.3.0`.
4. The `Publish release` workflow automatically creates the GitHub Release.
5. The `Publish Docker images` workflow builds and pushes images to GHCR.

Do not create a stable release tag while the features described in it have not been implemented and tested.

## Packages

The repository publishes two images:

- `ghcr.io/wendellsantoss/cs-erp-backend`
- `ghcr.io/wendellsantoss/cs-erp-frontend`

Generated tags:

- `latest`: latest run on the default branch.
- `vX.Y.Z`: version matching the Git tag.
- `sha-<commit>`: image identified by its source commit.

Example download:

```bash
docker pull ghcr.io/wendellsantoss/cs-erp-backend:latest
docker pull ghcr.io/wendellsantoss/cs-erp-frontend:latest
```

Images are published as GitHub Container Registry packages. On the first publication, check package visibility in GitHub Packages settings. Do not place secrets, passwords, or environment files inside images.

## Execution

The backend image requires the environment variables documented in `docs/INSTALLATION-AND-EXECUTION.md`, including the PostgreSQL URL and security configuration. The frontend image serves static files through Nginx; configure API routing in the deployment environment so requests to `/api` reach the backend.

The existing Docker Compose setup remains intended for the local database and API. Publishing images does not mean the system is production-ready.
