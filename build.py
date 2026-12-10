s=open('shell2.html').read()
icons=open('sm-icons.js').read().replace('"use strict";','')+'\n'+open('icons-extra.js').read()
rec=open('recipes.js').read().replace("if (typeof module !== 'undefined') module.exports = { RECIPES, fmtQty, scaled, shoppingList };","")
open('index.html','w').write(s.replace('/*__ICONS__*/',icons).replace('/*__RECIPES__*/',rec).replace('/*__APP__*/',open('app2.js').read()))
