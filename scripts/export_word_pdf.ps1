param(
    [Parameter(Mandatory=$true)][string]$InputDocx,
    [Parameter(Mandatory=$true)][string]$OutputPdf,
    [switch]$Replace
)
$ErrorActionPreference = 'Stop'
$sourcePath = (Resolve-Path -LiteralPath $InputDocx).Path
$targetPath = [System.IO.Path]::GetFullPath($OutputPdf)
if ([System.IO.Path]::GetExtension($sourcePath) -ne '.docx') { throw 'Input must be DOCX.' }
if ([System.IO.Path]::GetExtension($targetPath) -ne '.pdf') { throw 'Output must be PDF.' }
if ((Test-Path -LiteralPath $targetPath) -and -not $Replace) { throw 'Output exists. Use -Replace deliberately.' }
$targetDirectory = [System.IO.Path]::GetDirectoryName($targetPath)
[System.IO.Directory]::CreateDirectory($targetDirectory) | Out-Null
$wordApp = $null
$scriptDocument = $null
try {
    $wordApp = New-Object -ComObject Word.Application
    $wordApp.Visible = $false
    $wordApp.DisplayAlerts = 0
    $scriptDocument = $wordApp.Documents.Open($sourcePath, $false, $true)
    $scriptDocument.Repaginate()
    $scriptDocument.ExportAsFixedFormat($targetPath, 17)
    Write-Output $targetPath
} finally {
    if ($null -ne $scriptDocument) {
        $scriptDocument.Close(0)
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($scriptDocument) | Out-Null
    }
    if ($null -ne $wordApp) {
        $wordApp.Quit()
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($wordApp) | Out-Null
    }
}
