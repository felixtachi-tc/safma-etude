FROM nginx:alpine

ENV PORT=8080

COPY nginx.conf.template /etc/nginx/templates/default.conf.template
COPY index.html styles.css favicon.svg /usr/share/nginx/html/

EXPOSE 8080
