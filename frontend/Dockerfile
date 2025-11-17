FROM node:20-alpine

WORKDIR /app

COPY package.json yarn.lock* ./

RUN yarn install || (echo 'yarn.lock not found, running yarn install...' && yarn install)

COPY . .

EXPOSE 3001

CMD ["yarn", "start"]