# Face Detection with OpenCV

[English](#english) | [Italiano](#italiano)

## English

A small Python exercise using OpenCV and a Haar cascade to detect faces in a user-supplied image. It draws a rectangle around each detected face and either opens the result in a window or saves it to a file.

This example detects faces; it does not identify people or perform facial recognition. Detection results can vary with image quality, lighting and orientation.

### Setup and usage

Use Python and an isolated environment, then install the dependency:

```bash
python -m pip install -r requirements.txt
python facial.py path/to/image.jpg
```

The default mode requires a graphical desktop. To save the result instead, including on a headless machine:

```bash
python facial.py path/to/image.jpg --output annotated.jpg
```

Supply your own image. The original personal photos are not included. The classifier is loaded from the OpenCV installation.

The script originated as an exercise in [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Reconocimiento%20Facial). When separating it, the fixed local image path was replaced with a command-line argument, and an output option and input checks were added.

## Italiano

Un piccolo esercizio Python che usa OpenCV e un classificatore Haar per rilevare volti in un'immagine fornita dall'utente. Disegna un rettangolo attorno ai volti rilevati e mostra il risultato in una finestra oppure lo salva su file.

L'esempio rileva i volti: non identifica le persone e non effettua riconoscimento facciale. I risultati possono variare in base a qualità, illuminazione e orientamento dell'immagine.

### Installazione e utilizzo

Usa Python in un ambiente isolato e installa la dipendenza:

```bash
python -m pip install -r requirements.txt
python facial.py percorso/immagine.jpg
```

La modalità predefinita richiede un desktop grafico. Per salvare il risultato, anche su un sistema senza interfaccia grafica:

```bash
python facial.py percorso/immagine.jpg --output risultato.jpg
```

Usa una tua immagine. Le foto personali originali non sono incluse. Il classificatore viene caricato dall'installazione di OpenCV.

Lo script nasce come esercizio in [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Reconocimiento%20Facial). Durante la separazione, il percorso locale fisso è stato sostituito con un argomento da riga di comando e sono stati aggiunti controlli sull'input e un'opzione per salvare il risultato.
