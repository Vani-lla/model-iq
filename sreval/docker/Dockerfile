FROM python:3.10-slim
RUN apt-get update && apt-get install -y --no-install-recommends build-essential ripgrep tesseract-ocr && rm -rf /var/lib/apt/lists/*
ARG REQS=requirements-eval.txt
COPY ${REQS} /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt pytest
RUN python -c "import nltk; [nltk.download(p, download_dir='/usr/local/share/nltk_data', quiet=True) for p in ['punkt', 'stopwords', 'wordnet', 'omw-1.4', 'averaged_perceptron_tagger', 'vader_lexicon', 'words', 'brown']]" || true
ENV MPLBACKEND=Agg
RUN useradd -m -u 1000 agent
USER agent
WORKDIR /workspace
