# Define paths
$pythonPath = "C:\Users\LENOVO\AppData\Local\Programs\Python\Python312\python.exe"
$scriptPath = "C:\Users\LENOVO\Desktop\fundamental\scripts\data_fetcher.py"
$taskName = "WeeklyDataFetcher"

# Create action and trigger
$action = New-ScheduledTaskAction -Execute $pythonPath -Argument $scriptPath -WorkingDirectory "C:\Users\LENOVO\Desktop\fundamental"
$trigger = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Monday -At 9am

# Register task
Register-ScheduledTask -Action $action -Trigger $trigger -TaskName $taskName -Description "Runs data_fetcher.py weekly" -Force
Write-Host "Task '$taskName' registered successfully."
