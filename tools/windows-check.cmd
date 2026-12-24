@echo off
setlocal
set "PREFLIGHT_REPORT_DIR=%~dp0"
echo Checking Windows hardware and storage. No settings will be changed.
"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoLogo -NoProfile -NonInteractive -Command ^
 "$ErrorActionPreference='Stop'; $WarningPreference='SilentlyContinue';" ^
 "function Read-Section($title,[scriptblock]$query) { '['+$title+']'; try { $s = (& $query | Out-String -Width 180).Trim(); if ($s) { $s } else { 'No data' } } catch { 'Unavailable: '+$_.Exception.GetType().Name }; '' };" ^
 "$report = @(" ^
 " 'Linux Your Way - Windows preflight 1.0'; Get-Date -Format 'yyyy-MM-dd HH:mm';" ^
 " Read-Section 'Administrator' { ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator) };" ^
 " Read-Section 'Computer' { Get-CimInstance Win32_ComputerSystem | Select-Object Manufacturer,Model,@{n='RAM_GiB';e={[math]::Round($_.TotalPhysicalMemory/1GB,1)}} };" ^
 " Read-Section 'Board' { Get-CimInstance Win32_BaseBoard | Select-Object Manufacturer,Product,Version };" ^
 " Read-Section 'BIOS' { Get-CimInstance Win32_BIOS | Select-Object SMBIOSBIOSVersion,ReleaseDate };" ^
 " Read-Section 'Processor' { Get-CimInstance Win32_Processor | Select-Object -ExpandProperty Name };" ^
 " Read-Section 'Windows' { Get-CimInstance Win32_OperatingSystem | Select-Object Caption,BuildNumber,OSArchitecture };" ^
 " Read-Section 'Firmware' { Get-ComputerInfo -Property BiosFirmwareType | Select-Object -ExpandProperty BiosFirmwareType };" ^
 " Read-Section 'Secure Boot' { Confirm-SecureBootUEFI };" ^
 " Read-Section 'Disks' { Get-Disk | Sort-Object Number | Format-Table Number,BusType,PartitionStyle,HealthStatus,IsBoot,IsSystem,@{n='GiB';e={[math]::Round($_.Size/1GB,2)}} -AutoSize };" ^
 " Read-Section 'Partitions' { Get-Partition | Sort-Object DiskNumber,Offset | Format-Table DiskNumber,PartitionNumber,DriveLetter,Type,@{n='Offset_MiB';e={[math]::Round($_.Offset/1MB,2)}},@{n='Size_MiB';e={[math]::Round($_.Size/1MB,2)}} -AutoSize };" ^
 " Read-Section 'C and D' { Get-Volume | Where-Object { $_.DriveLetter -in 'C','D' } | Format-Table DriveLetter,DriveType,FileSystem,HealthStatus,@{n='Total_GiB';e={[math]::Floor($_.Size/1GB)}},@{n='Free_GiB';e={[math]::Floor($_.SizeRemaining/1GB)}} -AutoSize };" ^
 " Read-Section 'BitLocker status only' { Get-CimInstance -Namespace 'root\CIMV2\Security\MicrosoftVolumeEncryption' -ClassName Win32_EncryptableVolume | Where-Object { $_.DriveLetter -in 'C:','D:' } | Select-Object DriveLetter,ProtectionStatus,EncryptionMethod,@{n='ConversionStatus';e={ (Invoke-CimMethod -InputObject $_ -MethodName GetConversionStatus).ConversionStatus }} | Format-Table -AutoSize };" ^
 " Read-Section 'Windows sleep states' { & (Join-Path $env:SystemRoot 'System32\powercfg.exe') /a };" ^
 " Read-Section 'Selected hardware' { Get-CimInstance Win32_PnPEntity -Filter 'Present = TRUE' | Where-Object { $_.PNPClass -in 'Display','Biometric','Camera' -or ($_.PNPClass -eq 'Net' -and $_.DeviceID -like 'PCI*') -or $_.Name -match 'touchpad|precision touch|I2C HID|NPU|\u89e6\u6478\u677f|\u89e6\u63a7\u677f' } | Select-Object PNPClass,Name | Format-Table -AutoSize };" ^
 "); $file = Join-Path $env:PREFLIGHT_REPORT_DIR ('Windows-Preflight-'+(Get-Date -Format 'yyyyMMdd-HHmmss')+'.txt');" ^
 "$stream=[IO.File]::Open($file,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write); try { $writer=[IO.StreamWriter]::new($stream,[Text.Encoding]::UTF8); try { $writer.WriteLine(($report -join [Environment]::NewLine)) } finally { $writer.Dispose() } } finally { $stream.Dispose() }; Write-Host ('Report saved: '+[IO.Path]::GetFileName($file))"
if errorlevel 1 echo Report not saved. Copy this file to a writable folder and try again.
pause
endlocal
