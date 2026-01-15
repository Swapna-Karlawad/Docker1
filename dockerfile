# Use official Python image
FROM python:3.10-slim

# Set working directory
WORKDIR /

# Copy the Python file
COPY . .

# Run the program
CMD ["python", "temp.py"]
