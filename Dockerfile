FROM python:3.11-slim 

WORKDIR /app

COPY requirements.txt . 

RUN pip install -r requirements.txt 

COPY . .

# Copy and make the entrypoint script executable
COPY docker-entrypoint.sh /docker-entrypoint.sh
RUN chmod +x /docker-entrypoint.sh

EXPOSE 8000

# Replace CMD with ENTRYPOINT
ENTRYPOINT ["/docker-entrypoint.sh"]