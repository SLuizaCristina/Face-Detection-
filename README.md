# Face Detection em Tempo Real com OpenCV


## Objetivo

Demonstrar a aplicação de **visão computacional** para detecção de rostos em tempo real usando a webcam.
O projeto permite que o usuário ajuste parâmetros de detecção dinamicamente e visualize os resultados de forma interativa, servindo para fins educativos e de aprendizado em OpenCV.

---

## Execução

1. Certifique-se de ter Python 3 instalado no computador.
2. Instale a dependência necessária:

   ```bash
   pip install opencv-python
   ```
3. Navegue até a pasta do projeto e execute:

   ```bash
   python face_detect.py
   ```
4. Uma janela chamada `"Face Detection"` será aberta, mostrando o vídeo da webcam com os rostos detectados.
5. Pressione **`q`** para encerrar o programa.

---

## Dependências

* Python 3.x
* OpenCV (`opencv-python`)

> O script utiliza o Haar Cascade padrão do OpenCV (`haarcascade_frontalface_default.xml`), já incluído na biblioteca.

---

## Parâmetros ajustáveis

O aplicativo possui **sliders (trackbars)** para ajustar parâmetros do detector em tempo real:

| Parâmetro | Descrição                                                                                | Valores comuns             |
| --------- | ---------------------------------------------------------------------------------------- | -------------------------- |
| Scale x10 | Fator de escala da detecção. Ajusta a precisão da busca por rostos.                      | 1.1 a 2.0 (slider 11 a 20) |
| Neighbors | Número mínimo de vizinhos para validar um rosto. Quanto maior, mais restrita a detecção. | 1 a 20                     |

> Alterar esses valores permite observar **como a detecção muda dinamicamente**, ajustando sensibilidade e precisão.

---

## Código organizado

Estrutura do projeto:

```
face_detect/
│
├─ face_detect.py          # Script principal
├─ images/                 # Pasta para imagens ilustrativas
├─ requirements.txt        # Bibliotecas principais para o projeto Face Detection
└─ README.md               # Este arquivo
```

* `face_detect.py`: contém a captura de vídeo, detecção facial e interface com sliders.
* O Haar Cascade é carregado diretamente do OpenCV (`cv2.data.haarcascades`), sem necessidade de arquivo externo.

---

## Nota ética sobre uso de dados faciais

* Este projeto **não armazena nem compartilha imagens capturadas pela webcam**.
* A detecção é feita **localmente**, apenas para fins educativos.
* **Uso responsável**: evite usar este tipo de tecnologia sem consentimento explícito das pessoas.
* Respeite sempre a **privacidade** e siga regulamentações locais sobre captura e processamento de imagens faciais.

---

## Exemplo de funcionamento

1. Abra o programa, ajuste os sliders:

   * **Scale x10**: ajusta a sensibilidade da detecção.
   * **Neighbors**: ajusta a precisão do reconhecimento.
2. Observe os **retângulos azuis aparecendo sobre os rostos** em tempo real.
3. Ajustando os sliders, você percebe como muda a quantidade de rostos detectados.


## Requirements.txt

São as bibliotecas principais para o projeto.

`opencv-python==4.12.0`: versão estável do OpenCV que suporta Haar Cascade e funções básicas de vídeo e imagens.

`opencv-contrib-python==4.12.0.` : mesma versão do OpenCV com módulos extras, garantindo compatibilidade

`numpy==1.25.2`: versão estável do NumPy compatível com OpenCV 4.12.

### Para utilizar, é só seguir os seguintes passos:

Salve esse conteúdo em um arquivo chamado requirements.txt na raiz do seu projeto.

Para instalar todas as dependências, rode:
````
pip install -r requirements.txt
````
---

👨‍💻 Projeto desenvolvido para fins educacionais.
