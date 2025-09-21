import cv2
import os

# Caminho para o arquivo Haar Cascade salvo na mesma pasta do script
cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"

if not os.path.exists(cascade_path):
    raise FileNotFoundError(f"Arquivo XML não encontrado em: {cascade_path}")

# Carregar o classificador Haar Cascade
face_cascade = cv2.CascadeClassifier(cascade_path)

# Abrir a câmera 
cap = cv2.VideoCapture(0)

# Função "dummy" para os sliders (trackbars)
def nothing(x):
    pass

# Criar janela principal
cv2.namedWindow("Face Detection")

# Criar trackbars para ajuste dinâmico dos parâmetros
cv2.createTrackbar("Scale x10", "Face Detection", 11, 20, nothing)   # equivale a 1.1 até 2.0
cv2.createTrackbar("Neighbors", "Face Detection", 5, 20, nothing)    # equivale a 1 até 20

# === Loop principal ===
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Converter para escala de cinza
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Ler valores atuais dos sliders
    scale_val = cv2.getTrackbarPos("Scale x10", "Face Detection") / 10
    neighbors_val = cv2.getTrackbarPos("Neighbors", "Face Detection")

    # Garantir valores mínimos
    if scale_val < 1.1:
        scale_val = 1.1
    if neighbors_val < 1:
        neighbors_val = 1

    # Detectar rostos
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=scale_val,
        minNeighbors=neighbors_val,
        minSize=(30, 30),
    )

    # Desenhar retângulos ao redor dos rostos
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

    # Mostrar parâmetros na tela
    cv2.putText(
        frame,
        f"Scale: {scale_val:.1f}, Neighbors: {neighbors_val}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2,
    )

    # Exibir resultado
    cv2.imshow("Face Detection", frame)

    # Sair com 'q'
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
