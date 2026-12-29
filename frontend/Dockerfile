FROM node:20-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY next.config.mjs tsconfig.json ./
COPY src ./src
ARG NEXT_PUBLIC_BASE_PATH
ARG NEXT_PUBLIC_MONITOR_API_URL
RUN npm run build

FROM node:20-alpine
WORKDIR /app
ARG NEXT_PUBLIC_BASE_PATH
ENV NEXT_PUBLIC_BASE_PATH=${NEXT_PUBLIC_BASE_PATH}
ENV NODE_ENV=production
COPY --from=build /app/.next ./.next
COPY --from=build /app/node_modules ./node_modules
COPY --from=build /app/package.json ./package.json
COPY --from=build /app/next.config.mjs ./next.config.mjs
COPY --from=build /app/src ./src
EXPOSE 3000
CMD ["npm", "start"]
