# Auto Clicker / Key Presser

Aplicação em Python com interface gráfica para automatizar cliques do mouse ou pressionamento de teclas do teclado.

## 📋 Requisitos

- Python 3.7 ou superior
- Windows, macOS ou Linux

## 🚀 Instalação

1. Clone ou baixe este repositório

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 💻 Como Usar

### Iniciando a Aplicação

Execute o script principal:
```bash
python auto_clicker.py
```

### Funcionalidades

#### 1. **Tipo de Ação**
- **Clique do Mouse**: Automatiza cliques do botão esquerdo do mouse
- **Tecla do Teclado**: Automatiza o pressionamento de uma tecla específica

#### 2. **Configuração de Tecla**
Quando "Tecla do Teclado" estiver selecionado, você pode especificar qual tecla pressionar:
- Letras simples: `a`, `b`, `c`, etc.
- Teclas especiais: `space`, `enter`, `tab`, `esc`, etc.
- Teclas de função: `f1`, `f2`, `f3`, etc.

#### 3. **Intervalo**
Configure o intervalo em **milissegundos** entre cada ação:
- `100` = 0.1 segundos (10 ações por segundo)
- `500` = 0.5 segundos (2 ações por segundo)
- `1000` = 1 segundo (1 ação por segundo)

#### 4. **Tecla de Atalho**
- Tecla padrão: **F6**
- Pressione a tecla de atalho para **iniciar/pausar** a automação
- Você pode alterar a tecla de atalho clicando em "Definir Atalho"

### Configurações Salvas

As configurações são salvas automaticamente no arquivo `auto_clicker.ini` e serão restauradas na próxima execução.

## 📦 Criar Executável (Windows)

Para criar um executável único e evitar falsos positivos de antivírus, siga estas etapas:

### 1. Instalar PyInstaller

```bash
pip install pyinstaller
```

### 2. Criar o Executável

Use o comando abaixo para gerar um executável otimizado:

```bash
pyinstaller --onefile --windowed --name "AutoClicker" --icon=icon.ico auto_clicker.py
```

**Opções utilizadas:**
- `--onefile`: Cria um único arquivo executável
- `--windowed`: Remove a janela do console (interface apenas GUI)
- `--name`: Nome do executável
- `--icon`: Ícone do executável (opcional, crie ou baixe um arquivo .ico)

### 3. Adicionar Informações de Versão (Reduz Detecção de Antivírus)

Crie um arquivo chamado `version_info.txt`:

```
VSVersionInfo(
  ffi=FixedFileInfo(
    filevers=(1, 0, 0, 0),
    prodvers=(1, 0, 0, 0),
    mask=0x3f,
    flags=0x0,
    OS=0x40004,
    fileType=0x1,
    subtype=0x0,
    date=(0, 0)
  ),
  kids=[
    StringFileInfo(
      [
      StringTable(
        u'040904B0',
        [StringStruct(u'CompanyName', u'Sua Empresa'),
        StringStruct(u'FileDescription', u'Auto Clicker'),
        StringStruct(u'FileVersion', u'1.0.0.0'),
        StringStruct(u'InternalName', u'AutoClicker'),
        StringStruct(u'LegalCopyright', u'Copyright (C) 2026'),
        StringStruct(u'OriginalFilename', u'AutoClicker.exe'),
        StringStruct(u'ProductName', u'Auto Clicker'),
        StringStruct(u'ProductVersion', u'1.0.0.0')])
      ])
  ]
)
```

Então compile com:

```bash
pyinstaller --onefile --windowed --name "AutoClicker" --version-file=version_info.txt auto_clicker.py
```

### 4. Reduzir Detecções de Antivírus

**Dicas importantes:**

1. **Assine digitalmente o executável** (método mais eficaz)
   - Obtenha um certificado de assinatura de código
   - Use `signtool.exe` do Windows SDK para assinar

2. **Use UPX para compressão** (opcional):
   ```bash
   pip install pyinstaller[encryption]
   pyinstaller --onefile --windowed --upx-dir=C:\caminho\para\upx auto_clicker.py
   ```

3. **Adicione o executável às exceções do antivírus** durante o desenvolvimento

4. **Envie o executável para análise**:
   - Windows Defender: https://www.microsoft.com/en-us/wdsi/filesubmission
   - VirusTotal: https://www.virustotal.com

5. **Use PyArmor** para ofuscar o código (opcional):
   ```bash
   pip install pyarmor
   pyarmor pack --clean --onefile auto_clicker.py
   ```

### 5. Localizar o Executável

O executável estará na pasta `dist/AutoClicker.exe`

## ⚙️ Configuração Técnica

### Estrutura do Projeto

```
auto-clicker/
├── auto_clicker.py      # Script principal
├── requirements.txt     # Dependências
├── auto_clicker.ini     # Configurações salvas (gerado automaticamente)
└── README.md           # Este arquivo
```

### Dependências

- **PyQt5**: Interface gráfica
- **pynput**: Controle de mouse e teclado

## ⚠️ Avisos Importantes

1. **Uso Responsável**: Use esta ferramenta apenas para automação legítima e pessoal
2. **Jogos Online**: Não use em jogos online, pois pode violar os termos de serviço
3. **Antivírus**: Ferramentas de automação podem ser detectadas como malware por serem capazes de controlar mouse/teclado

## 🔧 Solução de Problemas

### A aplicação não inicia
- Verifique se todas as dependências estão instaladas
- Execute: `pip install -r requirements.txt`

### A tecla de atalho não funciona
- Certifique-se de que a aplicação está em execução
- Tente alterar para outra tecla (F5, F7, F8, etc.)

### Intervalo muito rápido
- Use valores maiores em milissegundos
- Mínimo recomendado: 50ms

### Permissões no macOS/Linux
- Pode ser necessário conceder permissões de acessibilidade
- macOS: Preferências do Sistema → Segurança e Privacidade → Privacidade → Acessibilidade

## 📝 Licença

Este projeto é fornecido como está, para uso pessoal e educacional.

## 🤝 Contribuindo

Sinta-se à vontade para abrir issues ou pull requests com melhorias!
