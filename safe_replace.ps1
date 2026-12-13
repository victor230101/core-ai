param(

    [string],

    [string]

)

python -m py_compile 

if (1 -eq 0) {

    Copy-Item  ".bak" -Force

    Move-Item   -Force

    Write-Host ""

    Write-Host "VALIDADO"

    Write-Host 

    Write-Host ""

}
else {

    Write-Host ""

    Write-Host "ERRO DE SINTAXE"

    Write-Host ""

}
