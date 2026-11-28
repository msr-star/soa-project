@echo off
echo ===================================================
echo Pushing CraveDash Mobility Services to GitHub...
echo ===================================================
cd /d "C:\Users\msroh\.gemini\antigravity\scratch\cravedash-engine"

git add .
git commit -m "feat: Add Live GPS Telemetry & Rider Dispatch Engine, Final Review Presentation and Cloud Deployment"
git push -u origin main

echo ===================================================
echo Code pushed to: https://github.com/msr-star/soa-project.git
echo Live Deployment URL: https://msr-star.github.io/soa-project/
echo ===================================================
pause
