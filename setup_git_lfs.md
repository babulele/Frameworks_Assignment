# Git LFS Setup Instructions

## Install Git LFS

### Windows:
```bash
# Download and install from: https://git-lfs.github.io/
# Or use chocolatey:
choco install git-lfs

# Or use winget:
winget install Git.Git-LFS
```

### After installation, run:
```bash
git lfs install
git lfs track "*.csv"
git lfs track "*.zip"
git lfs track "*.png"
git add .gitattributes
git commit -m "Add LFS tracking for large files"
```

## Alternative: Remove Large Files and Use Sample Data

If Git LFS is not available, you can:

1. **Remove large CSV files** from the repository
2. **Keep only the sample dataset** (metadata_sample.csv)
3. **Add instructions** for users to download the full dataset

### Files to remove:
- `metadata.csv` (original large file)
- `metadata_cleaned.csv` (large cleaned file)
- `metadata.csv.zip` (compressed original)

### Files to keep:
- `metadata_sample.csv` (10,000 rows - manageable size)
- All Python scripts
- All documentation
- All visualizations (PNG files)
- Requirements and setup files
