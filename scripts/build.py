"""Copy the static website into the hosting output directory."""
from pathlib import Path
import shutil

root = Path(__file__).resolve().parent.parent
output = root / 'dist'
if output.exists():
    shutil.rmtree(output)
output.mkdir()
for name in ('index.html', 'styles.css'):
    shutil.copy2(root / name, output / name)
# The unretouched original stays in the repository for reference but is not published.
shutil.copytree(root / 'assets', output / 'assets', dirs_exist_ok=True,
                ignore=shutil.ignore_patterns('alpine-hero.webp'))
