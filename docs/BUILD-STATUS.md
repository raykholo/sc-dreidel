# Build status

The model generator, rebuild pipeline, measurement checks, render pipeline, font and licensing are supplied. The actual model and images are pending execution.

The required queue invocation was refused with exit 2:

```
buildq run solidcraft /var/home/ray/builds/workshop/sc-dreidel --work --light --needs /var/home/ray/.local/bin/solidcraft-cli -- bash /var/home/ray/builds/workshop/sc-dreidel/.lane/job.sh
buildq: /var/home/ray/builds/workshop/sc-dreidel is not a worktree under ~/Documents/GitHub
```

No queue policy was changed or bypassed. Run `rebuild.sh` through buildq after this worktree is allowed. Python syntax compilation, shell syntax checking and command script generation passed. Kernel commands, face colour identifiers, geometry, triangle count, upright glyph rendering and all images remain unverified. The check script's text orientation checks establish coordinate frames, not optical recognition of the rendered glyphs.

Git initialization is also blocked: the supplied `.git` directory is read-only and this lane prohibits writing git metadata. No commit, push or repository initialization was attempted.
