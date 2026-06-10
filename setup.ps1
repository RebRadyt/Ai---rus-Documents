Write-Host "Загрузка установщика Ollama..."
$ollamaUrl = "https://ollama.ai/download/ollama-windows-amd64.exe"
$installerPath = "$env:TEMP\ollama-installer.exe"
Invoke-WebRequest -Uri $ollamaUrl -OutFile $installerPath

Write-Host "Установка Ollama..."
Start-Process -FilePath $installerPath -Wait

Write-Host "Ожидание завершения установки..."
Start-Sleep -Seconds 3

Write-Host "Запуск Ollama сервера..."
Start-Process -FilePath "ollama" -ArgumentList "serve" -NoNewWindow -PassThru

Write-Host "Ожидание запуска сервера..."
Start-Sleep -Seconds 5

Write-Host "Загрузка модели qwen3-code..."
ollama pull qwen3-code

Write-Host "Проверка загруженных моделей..."
ollama list

Write-Host "=== Установка завершена ==="
Write-Host "Ollama установлен, модель qwen3-code загружена"
Write-Host "Используйте: ollama run qwen3-code"