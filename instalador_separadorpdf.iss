; Script de instalação para SeparadorPDF
; Criado com Inno Setup 6

[Setup]
; Informações básicas do aplicativo
AppName=SeparadorPDF
AppVersion=1.0
AppPublisher=Seu Nome ou Empresa
AppPublisherURL=https://seusite.com
DefaultDirName={autopf}\SeparadorPDF
DefaultGroupName=SeparadorPDF
OutputDir=instalador_saida
OutputBaseFilename=SeparadorPDF_Instalador
Compression=lzma
SolidCompression=yes
WizardStyle=modern
SetupIconFile=iconePDF.ico
UninstallDisplayIcon={app}\SeparadorPDF.exe

; Requer Windows 10 ou superior
MinVersion=10.0

; Ícone do instalador (opcional - descomente se tiver um ícone)
; SetupIconFile=icone.ico

; Licença (opcional)
; LicenseFile=licenca.txt

[Languages]
Name: "brazilianportuguese"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Tasks]
Name: "desktopicon"; Description: "Criar atalho na Área de Trabalho"; GroupDescription: "Atalhos adicionais:"

[Files]
; Arquivo principal do aplicativo
Source: "SeparadorPDF_Pro.exe"; DestDir: "{app}"; Flags: ignoreversion

; Manual do usuário (inclui o PDF)
Source: "manual_usuario_separador_pdf.pdf"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
; Atalho no Menu Iniciar
Name: "{group}\SeparadorPDF"; Filename: "{app}\SeparadorPDF_Pro.exe"
Name: "{group}\Manual do Usuário"; Filename: "{app}\manual_usuario_separador_pdf.pdf"

; Atalho no Desktop (se o usuário marcar a opção)
Name: "{autodesktop}\SeparadorPDF"; Filename: "{app}\SeparadorPDF_Pro.exe"; Tasks: desktopicon

; Atalho para desinstalar
Name: "{group}\Desinstalar SeparadorPDF"; Filename: "{uninstallexe}"

[Run]
; Opção para executar o app após instalação
Filename: "{app}\SeparadorPDF_Pro.exe"; Description: "Executar SeparadorPDF agora"; Flags: nowait postinstall skipifsilent