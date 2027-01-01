#!/bin/bash
# Renderiza e entrega os vídeos do lote 2. Uso (na pasta videos): bash _comum/lote2.sh <de> <até>
export PYTHONIOENCODING=utf-8
i=0
while IFS='|' read -r v titulo legenda tags; do
  i=$((i+1))
  [ $i -lt $1 ] && continue
  [ $i -gt $2 ] && continue
  bash _comum/entregar.sh "$v" "$titulo" "$legenda Comenta aí e me segue pra mais 👇" "$tags" </dev/null | grep -a "PRONTO\|rror"
done <<'FIM'
e-se-a-gravidade-sumisse|E se a gravidade sumisse por 5 segundos?|O café virou bolinha e o Zé foi parar no teto! O que você seguraria primeiro?|#curiosidades #ciencia #gravidade #eSe #voceSabia
e-se-o-megalodonte-voltasse|E se o megalodonte voltasse?|Um tubarão maior que um ônibus. Você ainda entraria no mar?|#curiosidades #megalodonte #tubarao #mar #voceSabia
e-se-voce-morasse-em-marte|E se você morasse em Marte?|Lá o ano dura quase o dobro. Você se mudaria para lá?|#curiosidades #marte #espaco #ciencia #voceSabia
e-se-todos-os-insetos-sumissem|E se todos os insetos sumissem?|Parece um sonho, até você ver o que vem depois. Qual inseto você menos gosta?|#curiosidades #natureza #insetos #abelhas #voceSabia
e-se-voce-ficasse-invisivel|E se você ficasse invisível por um dia?|Tem um problema que os filmes não contam. Aonde você iria primeiro?|#curiosidades #ciencia #invisivel #eSe #voceSabia
e-se-voce-entendesse-os-animais|E se você entendesse o que os animais falam?|O Zé descobriu que o cachorro não para de conversar. Qual animal você queria ouvir?|#curiosidades #animais #cachorro #gato #voceSabia
e-se-chovesse-um-ano-sem-parar|E se chovesse um ano sem parar?|Nem o biscoito escapa! O que você faria preso em casa?|#curiosidades #chuva #natureza #eSe #voceSabia
e-se-voce-nunca-sentisse-dor|E se você nunca sentisse dor?|Parece superpoder, mas é um perigo. Qual dor você apagaria?|#curiosidades #corpohumano #saude #eSe #voceSabia
e-se-voce-vivesse-na-idade-media|E se você vivesse na Idade Média?|Sem chuveiro e sem internet. Quanto tempo você aguentaria?|#curiosidades #historia #idademedia #eSe #voceSabia
e-se-voce-ficasse-um-ano-sem-banho|E se você ficasse um ano sem tomar banho?|O nariz dos amigos do Zé não aguentou! Quanto tempo você já ficou sem?|#curiosidades #corpohumano #higiene #eSe #voceSabia
e-se-voce-comesse-so-doce|E se você comesse só doce por um mês?|O sonho de criança não termina bem. Qual doce você comeria primeiro?|#curiosidades #saude #doce #corpohumano #voceSabia
e-se-a-terra-tivesse-duas-luas|E se a Terra tivesse duas luas?|Noites mais claras e um mar bem diferente. Que nome você daria à nova Lua?|#curiosidades #lua #espaco #ciencia #voceSabia
e-se-o-plastico-desaparecesse|E se o plástico desaparecesse hoje?|Até a roupa do Zé se desfez! O que faria mais falta para você?|#curiosidades #plastico #meioambiente #ciencia #voceSabia
e-se-voce-engolisse-um-chiclete|E se você engolisse um chiclete?|Ele fica mesmo sete anos na barriga? Você acreditava nessa história?|#curiosidades #corpohumano #chiclete #mitoouverdade #voceSabia
FIM
echo "LOTE $1-$2 OK"
