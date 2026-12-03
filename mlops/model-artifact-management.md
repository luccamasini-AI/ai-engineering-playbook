# Gestão de Artefatos de Modelos de Machine Learning (MLOps)

> **Origem desta regra:** Durante a consolidação do monorepo acadêmico (`fiap-ai-coursework`), optou-se por remover o peso treinado `concrete_crack_mobilenetv3.pth` (5.93 MB) do histórico Git e publicá-lo via **GitHub Release** com link de download documentado.

## 1. Por que pesos de modelos NÃO vão no histórico Git
- O Git foi projetado para controle de versão de texto (diffs linha a linha), não para binários grandes ou mutáveis.
- Versionar arquivos `.pth`, `.pt`, `.h5`, `.onnx`, `.ckpt` ou `.pkl` diretamente em commits infla permanentemente o tamanho do clone, mesmo após remoção posterior.
- Em fluxos iterativos de treinamento, 10 versões de um modelo de 50 MB geram 500 MB de histórico irreversível e rapidamente atingem o limite rígido de 100 MB por arquivo do GitHub.

## 2. Padrão Adotado por Estágio de Maturidade

| Cenário | Destino Recomendado para Pesos de Modelo |
|---|---|
| **Projetos de portfólio / acadêmicos / releases versionadas** | **GitHub Releases** (anexar o `.pth`/`.h5`/`.onnx` em uma tag semântica como `v1.0.0-models`) + script/instrução `curl` em `artifacts/model/README.md` |
| **Modelos públicos compartilhados / Deep Learning** | **Hugging Face Hub** com card de modelo, métricas e versão da revisão (`revision=`) |
| **Ambientes corporativos / produção contínua** | **Model Registry dedicado** (MLflow, Vertex AI Model Registry, AWS S3 versionado + DVC) |

## 3. Checklist Obrigatório ao Publicar Projeto com Modelo Treinado
1. Adicionar `*.pth`, `*.pt`, `*.h5`, `*.ckpt`, `*.onnx`, `*.pkl` ao `.gitignore`.
2. Publicar o binário treinado em uma **GitHub Release** (ou Registry) com hash/versão claros.
3. Criar `artifacts/model/README.md` (ou seção no README principal) contendo o link direto de download e o comando exato para posicionar o arquivo no caminho esperado pelo código de inferência.
4. Garantir que o código valide a existência do arquivo com **Guard Clause** explícita, exibindo instrução amigável de download caso o peso ainda não tenha sido baixado localmente.
