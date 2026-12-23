# push.ps1

$repo = "https://github.com/satwikmishra1107/ai-engineering.git"

if (!(Test-Path ".git")) {
    git init
}

if (!(git remote)) {
    git branch -M main
    git remote add origin $repo
}

$branch = git branch --show-current

git status --short

$message = Read-Host "Enter commit message"
if ([string]::IsNullOrWhiteSpace($message)) {
    $message = "Update project"
}

git add .
git commit -m "$message"
git push -u origin $branch