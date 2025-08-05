< !DOCTYPE
html >
< html
lang = "pt-BR" >
< head >
< meta
charset = "UTF-8" >
< meta
name = "viewport"
content = "width=device-width, initial-scale=1.0" >
< title > Controle
de
Estoque - Chapas
de
Acrílico < / title >
< style >
*{
    margin: 0;
padding: 0;
box - sizing: border - box;
}

:root
{
    --primary - color:  # 6366f1;
        --primary - hover:  # 5b5bf6;
--secondary - color:  # 8b5cf6;
--success - color:  # 10b981;
--warning - color:  # f59e0b;
--danger - color:  # ef4444;
--dark - bg:  # 0f172a;
--dark - card:  # 1e293b;
--dark - border:  # 334155;
--dark - text:  # f1f5f9;
--light - bg:  # f8fafc;
--light - card:  # ffffff;
--light - border:  # e2e8f0;
--light - text:  # 1e293b;
--shadow: 0
4
px
6
px - 1
px
rgba(0, 0, 0, 0.1), 0
2
px
4
px - 1
px
rgba(0, 0, 0, 0.06);
--shadow - lg: 0
10
px
15
px - 3
px
rgba(0, 0, 0, 0.1), 0
4
px
6
px - 2
px
rgba(0, 0, 0, 0.05);
}

body
{
    font - family: 'Inter', -apple - system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', sans - serif;
background: linear - gradient(135
deg, var(--primary - color)
0 %, var(--secondary - color)
100 %);
min - height: 100
vh;
padding: 20
px;
transition: all
0.3
s
ease;
}

body.dark
{
    background: linear - gradient(135deg,  # 1e293b 0%, #0f172a 100%);
}

.container
{
    max - width: 1400px;
margin: 0
auto;
background: var(--light - card);
border - radius: 24
px;
box - shadow: var(--shadow - lg);
overflow: hidden;
backdrop - filter: blur(10
px);
border: 1
px
solid
var(--light - border);
}

.dark.container
{
    background: var(--dark - card);
border - color: var(--dark - border);
}

.header
{
    background: linear - gradient(135deg, var(--primary - color), var(--secondary - color));
padding: 30
px;
color: white;
position: relative;
overflow: hidden;
}

.header::before
{
    content: '';
position: absolute;
top: -50 %;
right: -50 %;
width: 100 %;
height: 200 %;
background: radial - gradient(circle, rgba(255, 255, 255, 0.1)
0 %, transparent
70 %);
animation: float
6
s
ease - in -out
infinite;
}

@keyframes


float
{
    0 %, 100 % {transform: translateY(0px) rotate(0
deg);}
50 % {transform: translateY(-20px) rotate(180
deg);}
}

.header - content
{
    position: relative;
z - index: 1;
display: flex;
justify - content: space - between;
align - items: center;
flex - wrap: wrap;
gap: 20
px;
}

.header
h1
{
    font - size: 2.5rem;
font - weight: 800;
text - shadow: 2
px
2
px
4
px
rgba(0, 0, 0, 0.3);
display: flex;
align - items: center;
gap: 15
px;
}

.header.icon
{
    font - size: 3rem;
animation: pulse
2
s
infinite;
}

@keyframes


pulse
{
    0 %, 100 % {transform: scale(1);}
50 % {transform: scale(1.1);}
}

.theme - toggle
{
    background: rgba(255, 255, 255, 0.2);
border: 2
px
solid
rgba(255, 255, 255, 0.3);
color: white;
padding: 12
px
24
px;
border - radius: 50
px;
cursor: pointer;
font - size: 1.1
rem;
font - weight: 600;
transition: all
0.3
s
ease;
backdrop - filter: blur(10
px);
display: flex;
align - items: center;
gap: 8
px;
}

.theme - toggle: hover
{
    background: rgba(255, 255, 255, 0.3);
transform: translateY(-2
px);
box - shadow: 0
8
px
25
px
rgba(0, 0, 0, 0.2);
}

.main - content
{
    padding: 40px;
display: grid;
grid - template - columns: 400
px
1
fr;
gap: 40
px;
min - height: 600
px;
}

.form - section
{
    background: var(--light - bg);
border - radius: 20
px;
padding: 30
px;
border: 1
px
solid
var(--light - border);
height: fit - content;
transition: all
0.3
s
ease;
}

.dark.form - section
{
    background: var(--dark - bg);
border - color: var(--dark - border);
}

.form - section: hover
{
    transform: translateY(-5px);
box - shadow: var(--shadow - lg);
}

.section - title
{
    font - size: 1.5rem;
font - weight: 700;
color: var(--light - text);
margin - bottom: 25
px;
display: flex;
align - items: center;
gap: 10
px;
}

.dark.section - title
{
    color: var(--dark - text);
}

.form - group
{
    margin - bottom: 20px;
}

.form - label
{
    display: block;
font - weight: 600;
color: var(--light - text);
margin - bottom: 8
px;
font - size: 0.95
rem;
}

.dark.form - label
{
    color: var(--dark - text);
}

.form - input,.form - select
{
    width: 100 %;
padding: 14
px
18
px;
border: 2
px
solid
var(--light - border);
border - radius: 12
px;
font - size: 1
rem;
background: var(--light - card);
color: var(--light - text);
transition: all
0.3
s
ease;
}

.dark.form - input,.dark.form - select
{
    background: var(--dark - card);
border - color: var(--dark - border);
color: var(--dark - text);
}

.form - input: focus, .form - select: focus
{
    outline: none;
border - color: var(--primary - color);
box - shadow: 0
0
0
3
px
rgba(99, 102, 241, 0.1);
transform: translateY(-2
px);
}

.form - row
{
    display: grid;
grid - template - columns: 1
fr
1
fr
1
fr;
gap: 15
px;
}

.color - input - group
{
    display: flex;
gap: 10
px;
align - items: end;
}

.color - input - group.form - select
{
    flex: 1;
}

.btn
{
    padding: 14px 28px;
border: none;
border - radius: 12
px;
font - size: 1
rem;
font - weight: 600;
cursor: pointer;
transition: all
0.3
s
ease;
display: inline - flex;
align - items: center;
gap: 8
px;
text - decoration: none;
justify - content: center;
}

.btn - primary
{
    background: linear - gradient(135deg, var(--primary - color), var(--primary - hover));
color: white;
box - shadow: var(--shadow);
}

.btn - primary: hover
{
    transform: translateY(-2px);
box - shadow: var(--shadow - lg);
}

.btn - secondary
{
    background: var(--light - border);
color: var(--light - text);
}

.dark.btn - secondary
{
    background: var(--dark - border);
color: var(--dark - text);
}

.btn - secondary: hover
{
    background: var(--primary - color);
color: white;
}

.btn - small
{
    padding: 10px 20px;
font - size: 0.9
rem;
}

.btn - success
{
    background: var(--success - color);
color: white;
}

.btn - warning
{
    background: var(--warning - color);
color: white;
}

.btn - danger
{
    background: var(--danger - color);
color: white;
}

.form - actions
{
    display: flex;
gap: 12
px;
margin - top: 30
px;
}

.table - section
{
    background: var(--light - card);
border - radius: 20
px;
padding: 30
px;
border: 1
px
solid
var(--light - border);
overflow: hidden;
}

.dark.table - section
{
    background: var(--dark - card);
border - color: var(--dark - border);
}

.table - header
{
    display: flex;
justify - content: space - between;
align - items: center;
margin - bottom: 25
px;
flex - wrap: wrap;
gap: 20
px;
}

.filter - group
{
    display: flex;
gap: 15
px;
align - items: center;
}

.table - container
{
    overflow - x: auto;
border - radius: 12
px;
border: 1
px
solid
var(--light - border);
max - height: 500
px;
overflow - y: auto;
}

.dark.table - container
{
    border - color: var(--dark - border);
}

.table
{
    width: 100 %;
border - collapse: collapse;
background: var(--light - card);
}

.dark.table
{
    background: var(--dark - card);
}

.table
th
{
    background: var(--light - bg);
color: var(--light - text);
font - weight: 700;
padding: 16
px;
text - align: left;
border - bottom: 2
px
solid
var(--light - border);
position: sticky;
top: 0;
z - index: 10;
}

.dark.table
th
{
    background: var(--dark - bg);
color: var(--dark - text);
border - color: var(--dark - border);
}

.table
td
{
    padding: 16px;
border - bottom: 1
px
solid
var(--light - border);
color: var(--light - text);
}

.dark.table
td
{
    border - color: var(--dark - border);
color: var(--dark - text);
}

.table
tr: hover
{
    background: var(--light - bg);
}

.dark.table
tr: hover
{
    background: var(--dark - bg);
}

.color - indicator
{
    width: 20px;
height: 20
px;
border - radius: 50 %;
display: inline - block;
margin - right: 8
px;
border: 2
px
solid
var(--light - border);
vertical - align: middle;
}

.dark.color - indicator
{
    border - color: var(--dark - border);
}

.stats
{
    background: linear - gradient(135deg, var(--success - color),  # 059669);
color: white;
padding: 20
px;
border - radius: 16
px;
margin - top: 25
px;
text - align: center;
font - weight: 600;
font - size: 1.1
rem;
}

.modal
{
    display: none;
position: fixed;
top: 0;
left: 0;
width: 100 %;
height: 100 %;
background: rgba(0, 0, 0, 0.5);
backdrop - filter: blur(5
px);
z - index: 1000;
align - items: center;
justify - content: center;
}

.modal.active
{
    display: flex;
}

.modal - content
{
    background: var(--light - card);
border - radius: 20
px;
padding: 30
px;
max - width: 500
px;
width: 90 %;
border: 1
px
solid
var(--light - border);
animation: modalSlideIn
0.3
s
ease - out;
}

.dark.modal - content
{
    background: var(--dark - card);
border - color: var(--dark - border);
}

@keyframes


modalSlideIn
{
from

{
    opacity: 0;
transform: translateY(-50
px) scale(0.9);
}
to
{
    opacity: 1;
transform: translateY(0)
scale(1);
}
}

.modal - header
{
    font - size: 1.5rem;
font - weight: 700;
color: var(--light - text);
margin - bottom: 20
px;
}

.dark.modal - header
{
    color: var(--dark - text);
}

.color - picker
{
    width: 60px;
height: 40
px;
border: none;
border - radius: 8
px;
cursor: pointer;
}

.toast
{
    position: fixed;
top: 20
px;
right: 20
px;
padding: 16
px
20
px;
border - radius: 12
px;
color: white;
font - weight: 600;
z - index: 2000;
animation: toastSlideIn
0.3
s
ease - out;
max - width: 300
px;
}

.toast.success
{
    background: var(--success - color);
}

.toast.error
{
    background: var(--danger - color);
}

.toast.warning
{
    background: var(--warning - color);
}

@keyframes


toastSlideIn
{
from

{
    opacity: 0;
transform: translateX(100 %);
}
to
{
    opacity: 1;
transform: translateX(0);
}
}

.empty - state
{
    text - align: center;
padding: 60
px
20
px;
color:  # 64748b;
}

.empty - state.icon
{
    font - size: 4rem;
margin - bottom: 20
px;
opacity: 0.5;
}

.quantity - badge
{
    background: var(--primary - color);
color: white;
padding: 4
px
12
px;
border - radius: 20
px;
font - size: 0.85
rem;
font - weight: 600;
}

.action - buttons
{
    display: flex;
gap: 8
px;
}

@media(max - width

: 1024
px) {
    .main - content
{
    grid - template - columns: 1fr;
gap: 30
px;
}

.header
h1
{
    font - size: 2rem;
}

.form - row
{
    grid - template - columns: 1fr;
}
}

@media(max - width

: 768
px) {
    body
{
    padding: 10px;
}

.main - content
{
    padding: 20px;
}

.header
{
    padding: 20px;
}

.header
h1
{
    font - size: 1.5rem;
}

.header - content
{
    flex - direction: column;
text - align: center;
}

.table - header
{
    flex - direction: column;
align - items: stretch;
}
}
< / style >
    < / head >
        < body >
        < div


class ="container" >

< header


class ="header" >

< div


class ="header-content" >

< h1 >
< span


class ="icon" > 📋 < / span >


Controle
de
Estoque - Chapas
de
Acrílico
< / h1 >
< button


class ="theme-toggle" onclick="toggleTheme()" >

< span
id = "theme-icon" >🌙 < / span >
< span
id = "theme-text" > Modo
Escuro < / span >
< / button >
< / div >
< / header >

< div


class ="main-content" >

< !-- Formulário -->
< div


class ="form-section" >

< h2


class ="section-title" >

< span >➕ < / span >
Adicionar
Chapa
< / h2 >

< form
id = "sheet-form" >
< div


class ="form-row" >

< div


class ="form-group" >

< label


class ="form-label" > Largura (mm) < / label >

< input
type = "number"
id = "largura"


class ="form-input" min="1" required >

< / div >
< div


class ="form-group" >

< label


class ="form-label" > Altura (mm) < / label >

< input
type = "number"
id = "altura"


class ="form-input" min="1" required >

< / div >
< div


class ="form-group" >

< label


class ="form-label" > Espessura (mm) < / label >

< input
type = "number"
id = "espessura"


class ="form-input" min="1" required >

< / div >
< / div >

< div


class ="form-group" >

< label


class ="form-label" > Cor < / label >

< div


class ="color-input-group" >

< select
id = "cor"


class ="form-select" required >

< option
value = "" > Selecione
uma
cor < / option >
< / select >
< button
type = "button"


class ="btn btn-secondary btn-small" onclick="openColorModal()" >


+ Cor
< / button >
< / div >
< / div >

< div


class ="form-group" >

< label


class ="form-label" > Quantidade < / label >

< input
type = "number"
id = "quantidade"


class ="form-input" min="1" value="1" required >

< / div >

< div


class ="form-actions" >

< button
type = "submit"


class ="btn btn-primary" >

< span >✅ < / span >
Adicionar
< / button >
< button
type = "button"


class ="btn btn-secondary" onclick="clearForm()" >

< span >🗑️ < / span >
Limpar
< / button >
< / div >
< / form >
< / div >

< !-- Tabela -->
< div


class ="table-section" >

< div


class ="table-header" >

< h2


class ="section-title" >

< span >📊 < / span >
Estoque
Atual
< / h2 >
< div


class ="filter-group" >

< label


class ="form-label" > Filtrar por cor:<

    / label >
< select
id = "filter-cor"


class ="form-select" style="width: 200px;" onchange="filterData()" >

< option
value = "" > Todas as cores < / option >
< / select >
< button


class ="btn btn-secondary btn-small" onclick="loadData()" >

< span >🔄 < / span >
Atualizar
< / button >
< / div >
< / div >

< div


class ="table-container" >

< table


class ="table" id="stock-table" >

< thead >
< tr >
< th > ID < / th >
< th > Dimensões(L×A×E) < / th >
< th > Cor < / th >
< th > Quantidade < / th >
< th > Data < / th >
< th > Ações < / th >
< / tr >
< / thead >
< tbody
id = "table-body" >
< !-- Dados
serão
inseridos
aqui -->
< / tbody >
< / table >
< / div >

< div


class ="stats" id="stats" >

< span >📈 < / span >
Carregando
estatísticas...
< / div >
< / div >
< / div >
< / div >

< !-- Modal
para
adicionar
cor -->
< div


class ="modal" id="color-modal" >

< div


class ="modal-content" >

< h3


class ="modal-header" > Adicionar Cor Personalizada < / h3 >

< div


class ="form-group" >

< label


class ="form-label" > Nome da cor < / label >

< input
type = "text"
id = "color-name"


class ="form-input" placeholder="Ex: Azul Oceano" >

< / div >
< div


class ="form-group" >

< label


class ="form-label" > Cor < / label >

< input
type = "color"
id = "color-picker"


class ="color-picker" value="#3b82f6" >

< / div >
< div


class ="form-actions" >

< button


class ="btn btn-primary" onclick="saveCustomColor()" >

< span >💾 < / span >
Salvar
< / button >
< button


class ="btn btn-secondary" onclick="closeColorModal()" >


Cancelar
< / button >
< / div >
< / div >
< / div >

< !-- Modal
para
editar
quantidade -->
< div


class ="modal" id="quantity-modal" >

< div


class ="modal-content" >

< h3


class ="modal-header" > Editar Quantidade < / h3 >

< div


class ="form-group" >

< label


class ="form-label" > Nova quantidade < / label >

< input
type = "number"
id = "new-quantity"


class ="form-input" min="1" >

< / div >
< div


class ="form-actions" >

< button


class ="btn btn-primary" onclick="saveQuantity()" >

< span >💾 < / span >
Salvar
< / button >
< button


class ="btn btn-secondary" onclick="closeQuantityModal()" >


Cancelar
< / button >
< / div >
< / div >
< / div >

< script >
// Dados
simulando
banco
de
dados
local
let
sheets = JSON.parse(localStorage.getItem('acrylic_sheets') | | '[]');
let
customColors = JSON.parse(localStorage.getItem('custom_colors') | | '[]');
let
currentEditId = null;
let
nextId = Math.max(...
sheets.map(s= > s.id | | 0), 0) + 1;

const
defaultColors = [
    {name: 'Transparente', hex: '#ffffff'},
    {name: 'Branco', hex: '#ffffff'},
    {name: 'Preto', hex: '#000000'},
    {name: 'Vermelho', hex: '#ef4444'},
    {name: 'Azul', hex: '#3b82f6'},
    {name: 'Verde', hex: '#10b981'},
    {name: 'Amarelo', hex: '#f59e0b'},
    {name: 'Rosa', hex: '#ec4899'},
    {name: 'Laranja', hex: '#f97316'},
    {name: 'Roxo', hex: '#8b5cf6'}
];

// Inicialização
document.addEventListener('DOMContentLoaded', function()
{
    loadTheme();
updateColorSelects();
loadData();

document.getElementById('sheet-form').addEventListener('submit', addSheet);
});

// Tema
function
toggleTheme()
{
    const
body = document.body;
const
isDark = body.classList.toggle('dark');

const
themeIcon = document.getElementById('theme-icon');
const
themeText = document.getElementById('theme-text');

if (isDark)
{
    themeIcon.textContent = '☀️';
themeText.textContent = 'Modo Claro';
} else {
    themeIcon.textContent = '🌙';
themeText.textContent = 'Modo Escuro';
}

localStorage.setItem('dark_mode', isDark);
}

function
loadTheme()
{
    const
isDark = localStorage.getItem('dark_mode') == = 'true';
if (isDark)
{
    document.body.classList.add('dark');
document.getElementById('theme-icon').textContent = '☀️';
document.getElementById('theme-text').textContent = 'Modo Claro';
}
}

// Cores
function
updateColorSelects()
{
    const
allColors = [...defaultColors, ...customColors];
const
corSelect = document.getElementById('cor');
const
filterSelect = document.getElementById('filter-cor');

// Limpar
opções
existentes(exceto
a
primeira)
corSelect.innerHTML = '<option value="">Selecione uma cor</option>';
filterSelect.innerHTML = '<option value="">Todas as cores</option>';

allColors.forEach(color= > {
    const
option1 = new
Option(color.name, color.name);
const
option2 = new
Option(color.name, color.name);
corSelect.add(option1);
filterSelect.add(option2);
});
}

function
openColorModal()
{
    document.getElementById('color-modal').classList.add('active');
document.getElementById('color-name').focus();
}

function
closeColorModal()
{
    document.getElementById('color-modal').classList.remove('active');
document.getElementById('color-name').value = '';
document.getElementById('color-picker').value = '#3b82f6';
}

function
saveCustomColor()
{
    const
name = document.getElementById('color-name').value.trim();
const
hex = document.getElementById('color-picker').value;

if (!name)
{
    showToast('Digite um nome para a cor!', 'warning');
return;
}

if (customColors.some(c= > c.name === name) | | defaultColors.some(c= > c.name === name)) {
showToast('Cor com este nome já existe!', 'error');
return;
}

customColors.push({name, hex});
localStorage.setItem('custom_colors', JSON.stringify(customColors));
updateColorSelects();
closeColorModal();
showToast(`Cor
'${name}'
adicionada
com
sucesso!`, 'success');
}

// Chapas
function
addSheet(e)
{
    e.preventDefault();

const
largura = parseInt(document.getElementById('largura').value);
const
altura = parseInt(document.getElementById('altura').value);
const
espessura = parseInt(document.getElementById('espessura').value);
const
cor = document.getElementById('cor').value;
const
quantidade = parseInt(document.getElementById('quantidade').value);

if (!largura | | !altura | | !espessura | | !cor | | !quantidade)
{
showToast('Preencha todos os campos!', 'warning');
return;
}

// Verificar
se
já
existe
chapa
igual
const
existing = sheets.find(s= >
s.largura == = largura & &
s.altura == = altura & &
s.espessura == = espessura & &
s.cor == = cor
);

if (existing) {
existing.quantidade += quantidade;
showToast(`Quantidade
atualizada! Total: ${existing.quantidade}
`, 'success');
} else {
const
newSheet = {
    id: nextId + +,
    largura,
altura,
espessura,
cor,
quantidade,
data: new
Date().toISOString()
};
sheets.push(newSheet);
showToast('Chapa adicionada com sucesso!', 'success');
}

localStorage.setItem('acrylic_sheets', JSON.stringify(sheets));
clearForm();
loadData();
}

function
removeSheet(id)
{
if (confirm('Deseja realmente remover esta chapa?'))
{
sheets = sheets.filter(s= > s.id != = id);
localStorage.setItem('acrylic_sheets', JSON.stringify(sheets));
loadData();
showToast('Chapa removida com sucesso!', 'success');
}
}

function
editQuantity(id)
{
    const
sheet = sheets.find(s= > s.id == = id);
if (!sheet)
    return;

currentEditId = id;
document.getElementById('new-quantity').value = sheet.quantidade;
document.getElementById('quantity-modal').classList.add('active');
document.getElementById('new-quantity').focus();
}

function
closeQuantityModal()
{
document.getElementById('quantity-modal').classList.remove('active');
currentEditId = null;
}

function
saveQuantity()
{
const
newQty = parseInt(document.getElementById('new-quantity').value);

if (!newQty | | newQty <= 0) {
showToast('Digite uma quantidade válida!', 'warning');
return;
}

const
sheet = sheets.find(s= > s.id == = currentEditId);
if (sheet) {
sheet.quantidade = newQty;
localStorage.setItem('acrylic_sheets', JSON.stringify(sheets));
loadData();
showToast('Quantidade atualizada com sucesso!', 'success');
}

closeQuantityModal();
}

function
clearForm()
{
    document.getElementById('sheet-form').reset();
document.getElementById('quantidade').value = '1';
}

// Dados
e
tabela
function
loadData()
{
    const
tbody = document.getElementById('table-body');
const
filter = document.getElementById('filter-cor').value;

let
filteredSheets = sheets;
if (filter)
{
filteredSheets = sheets.filter(s= > s.cor == = filter);
}

if (filteredSheets.length === 0) {
tbody.innerHTML = `
< tr >
< td
colspan = "6"


class ="empty-state" >

< div


class ="icon" > 📦 < / div >

< p > Nenhuma
chapa
encontrada < / p >
< / td >
< / tr >
`;
} else {
tbody.innerHTML = filteredSheets.map(sheet= > {
    const
colorData = [...defaultColors, ...customColors].find(c= > c.name == = sheet.cor);
const
colorHex = colorData ? colorData.hex: '#cccccc';
const
date = new
Date(sheet.data).toLocaleDateString('pt-BR');

return `
< tr >
< td >${sheet.id} < / td >
< td >${sheet.largura}×${sheet.altura}×${sheet.espessura} < / td >
< td >
< span


class ="color-indicator" style="background-color: ${colorHex}" > < / span >

${sheet.cor}
< / td >
< td > < span


class ="quantity-badge" > ${sheet.quantidade} < / span > < / td >

< td >${date} < / td >
< td >
< div


class ="action-buttons" >

< button


class ="btn btn-warning btn-small" onclick="editQuantity(${sheet.id})" >

✏️
Editar
< / button >
< button


class ="btn btn-danger btn-small" onclick="removeSheet(${sheet.id})" >

🗑️
Remover
< / button >
< / div >
< / td >
< / tr >
`;
}).join('');
}

updateStats();
}

function
filterData()
{
    loadData();
}

function
updateStats()
{
    const
totalSheets = sheets.reduce((sum, sheet) = > sum + sheet.quantidade, 0);
const
totalTypes = sheets.length;
const
uniqueColors = [...new Set(sheets.map(s= > s.cor))].length;

document.getElementById('stats').innerHTML = `
                                             < span >📈 < / span >
                                                           Total: ${totalTypes}
tipos
diferentes | ${totalSheets}
chapas | ${uniqueColors}
cores
`;
}

// Utilitários
function
showToast(message, type='success')
{
// Remover
toast
existente
const
existingToast = document.querySelector('.toast');
if (existingToast)
{
    existingToast.remove();
}

const
toast = document.createElement('div');
toast.className = `toast ${type}
`;
toast.textContent = message;

document.body.appendChild(toast);

setTimeout(() = > {
    toast.remove();
}, 3000);
}

// Fechar
modals
clicando
fora
document.addEventListener('click', function(e)
{
if (e.target.classList.contains('modal'))
{
    e.target.classList.remove('active');
}
});

// Atalhos
de
teclado
document.addEventListener('keydown', function(e)
{
// ESC
para
fechar
modals
if (e.key === 'Escape')
{
    document.querySelectorAll('.modal.active').forEach(modal= > {
        modal.classList.remove('active');
});
}

// Enter
para
salvar
em
modals
if (e.key === 'Enter' & & document.querySelector('.modal.active')) {
if (document.getElementById('color-modal').classList.contains('active'))
{
saveCustomColor();
} else if (document.getElementById('quantity-modal').classList.contains('active')) {
saveQuantity();
}
}
});

// Dados
de
exemplo
para
demonstração
if (sheets.length === 0)
{
    const
exampleSheets = [
    {
        id: 1,
        largura: 1000,
        altura: 2000,
        espessura: 3,
        cor: 'Transparente',
        quantidade: 5,
        data: new Date('2024-01-15').toISOString()
    },
    {
        id: 2,
        largura: 500,
        altura: 1000,
        espessura: 5,
        cor: 'Branco',
        quantidade: 10,
        data: new Date('2024-01-20').toISOString()
    },
    {
        id: 3,
        largura: 800,
        altura: 1200,
        espessura: 2,
        cor: 'Azul',
        quantidade: 3,
        data: new Date('2024-01-25').toISOString()
    }
];

sheets = exampleSheets;
nextId = 4;
localStorage.setItem('acrylic_sheets', JSON.stringify(sheets));
}
< / script >
    < / body >
        < / html >