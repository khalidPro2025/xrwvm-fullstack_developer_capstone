FROM node:22-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install --omit=dev --no-audit --no-fund
COPY app.js dealership.js review.js ./
USER node
EXPOSE 3030
CMD ["node", "app.js"]
