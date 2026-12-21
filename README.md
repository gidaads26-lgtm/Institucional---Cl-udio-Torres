# Site de Cláudio Torres

Site institucional de uma página: Hipnoterapeuta Clínico, especialista em ansiedade, Campo Grande/MS e online.

## Pastas

- `site/`: o site publicado. `index.html` já tem o CSS, o JavaScript e as fotos embutidos. Os vídeos dos depoimentos ficam em `site/videos/`.
- `fonte/`: os arquivos usados para gerar o site.
  - `template.html`: o modelo com todo o texto, o layout e os efeitos;
  - `build.py`: os dados do profissional (WhatsApp, Instagram, endereço, domínio, depoimentos);
  - `gerar_imagens.py`: gera a imagem de compartilhamento (`og-image.jpg`) e os ícones;
  - `fotos/`: as fotos usadas no site. Os originais ficam em `fotos/originais/`.
- `vercel.json`: publica a pasta `site/` na Vercel, sem build.

## Como atualizar

1. Abra `fonte/build.py` e mude o que precisar no topo do arquivo:
   - `ENDERECO` e `CEP`: com o endereço preenchido, o site mostra o endereço e o link "Ver no mapa";
   - `GOOGLE_NEGOCIO`: o link do perfil no Google. Sem ele, o ícone abre uma busca no Google Maps;
   - `DOMINIO`: o endereço final do site, sem barra no fim. É usado no cartão de compartilhamento do WhatsApp;
   - `FOTO_CONSULTORIO`: coloque a foto em `fonte/fotos/` e escreva o nome do arquivo aqui;
   - `DEPOIMENTOS`: nome e tema de cada vídeo, se quiser exibir.
2. Para trocar uma foto, substitua o arquivo em `fonte/fotos/`, mantendo o mesmo nome. Use no máximo 1000px de largura.
3. Rode:
   ```
   cd fonte
   python3 gerar_imagens.py   # só se mudou a foto principal ou o domínio
   python3 build.py
   ```
4. Se mudou a imagem de compartilhamento, aumente `OG_V` no `build.py` antes do build. O WhatsApp guarda a prévia em cache. Para testar, mande o link com `?v=2` no fim.

## Publicar na Vercel

1. Suba esta pasta num repositório do GitHub.
2. Na Vercel, importe o repositório. Não precisa de framework nem de comando de build: o `vercel.json` já aponta para `site/`.
3. Depois do primeiro deploy, copie o endereço final, coloque em `DOMINIO` no `build.py`, rode o build de novo e faça um novo commit.

## Publicar na HostGator (endereço definitivo: claudiotorresterapeuta.com.br)

1. Compacte o **conteúdo** da pasta `site/` num .zip: `index.html`, `.htaccess`, `og-image.jpg`, os ícones e a pasta `videos`.
2. No cPanel, abra o Gerenciador de Arquivos, entre em `public_html` e clique em Carregar para enviar o .zip.
3. Clique com o botão direito no .zip, escolha Extrair e deixe `/public_html` como destino. Depois, apague o .zip.
4. O `.htaccess` é um arquivo oculto. Para vê-lo, use Configurações → Mostrar arquivos ocultos.
5. A cada atualização do site, rode o build e repita os passos 1 a 3.

