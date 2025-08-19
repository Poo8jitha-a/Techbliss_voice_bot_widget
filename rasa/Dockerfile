FROM rasa/rasa:3.6.20
WORKDIR /app
COPY . /app
RUN rasa train
CMD ["run", "--enable-api", "--cors", "*", "--debug"]
