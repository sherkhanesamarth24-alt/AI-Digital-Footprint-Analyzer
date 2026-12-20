
Write-Host "GitHub Auto-Push Started..." -ForegroundColor Green

while ($true) {
    Start-Sleep -Seconds 5

    $changes = git status --porcelain

    if ($changes) {
        Write-Host "Changes detected. Waiting..." -ForegroundColor Yellow

        Start-Sleep -Seconds 8

        $changes = git status --porcelain

        if ($changes) {
            git add -A

            git commit -m "Auto update: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"

            if ($LASTEXITCODE -eq 0) {
                git push -u origin HEAD

                if ($LASTEXITCODE -eq 0) {
                    Write-Host "GitHub Updated Successfully!" -ForegroundColor Green
                }
                else {
                    Write-Host "Push failed. Check GitHub connection." -ForegroundColor Red
                }
            }
        }
    }
}
