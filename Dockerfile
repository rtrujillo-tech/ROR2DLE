FROM nginx:alpine
COPY . /usr/share/nginx/html
COPY assets/ /usr/share/nginx/html/assets
COPY data/ /usr/share/nginx/data
