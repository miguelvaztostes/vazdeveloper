# V² Vaz Venture — site

Site estático (HTML, CSS e um pouco de JS, sem build) da nova fase da Vaz Developer.

- `index.html`: página única com as frentes **V² Consulting**, **V² Labs** e **V² Venture**.
- `styles.css`: paleta e tipografia do manual da marca (#18243D, #30C77C, #F4F4F4, #2D2D2D; Arial Rounded MT Bold nos títulos).
- `script.js`: links de WhatsApp com mensagem pronta, ano do rodapé e animação de entrada.
- `assets/brand/`: símbolo V² e logo horizontal em SVG (versões para fundo claro e escuro) e favicon.
- `tools/gerar-marca.py`: script que gera esses SVGs.

## Símbolo V²

O símbolo original foi mantido (chaves do código envolvendo a lâmpada, cujo bulbo já forma um V). A única mudança é o **²** em verde, como expoente, no canto superior direito. No logo horizontal, "Developer" virou "Venture", com a mesma estrutura `</ Vaz` / `Venture >`.

## Rodar localmente

Abra `index.html` no navegador, ou sirva a pasta:

```sh
cd site && python3 -m http.server 8080
```

Para publicar, aponte a hospedagem atual de vazdeveloper.com.br para a pasta `site/`.
