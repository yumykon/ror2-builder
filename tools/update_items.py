"""Atualiza data/items-{en,pt}.json (balanceamento + itens novos).
Fonte: riskofrain2.wiki.gg (Module:Items/Data e Module:Equipment/Data), 22/12/2026.
Cores: {y:dano} {g:cura} {b:utilidade} {r:vida/perigo} {p:void} {s:por stack}
"""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
TAGS = dict(y="yellow", g="green", b="blue", r="red", p="purple", s="gray")

def mk(s):
    prev = None
    while prev != s:  # resolve marcações aninhadas de dentro para fora
        prev = s
        s = re.sub(r"\{([ygbrps]):([^{}]*)\}", lambda m: f"<{TAGS[m[1]]}>{m[2]}</{TAGS[m[1]]}>", s)
    return s

# ---------- correções em itens existentes: id -> [(antigo, novo)] por idioma ----------
FIX_EN = {
 "chronic_expansion": [("increase your", "increases your"), ("3.5</yellow>", "3.5%</yellow>")],
 "warped_echo": [("20%", "10%")],
 "breaching_fin": [("15s", "10s")],
 "brainstalks": [("have 0.5s cooldowns", "have no cooldowns")],
 "networked_suffering": [("50%", "45%")],
 "sonorous_whispers": [("4%", "5%")],
}
FIX_PT = {
 "warped_echo": [("20%", "10%")],
 "breaching_fin": [("15s", "10s")],
 "brainstalks": [("habilidades têm 0.5s de recarga", "habilidades não têm recarga")],
 "networked_suffering": [("50%", "45%")],
 "sonorous_whispers": [("4%", "5%")],
}
NEW_DESC_EN = {
 "n_kuhana_s_opinion": "Store {g:100%} {s:(+100% per stack)} of healing as {g:Soul Energy}. After your {g:Soul Energy} reaches {g:10%} of your {g:maximum health}, {y:fire a skull} that deals {y:250%} {s:(+250% per stack)} damage plus an amount equal to {y:250%} of your {g:Soul Energy}.",
 "spare_drone_parts": "Gain {y:Col. Droneman}. Drones gain {y:+25%} {s:(+25% per stack)} attack speed and cooldown reduction. Drones gain {y:10%} chance to fire a {y:missile} on hit, dealing {y:150%} TOTAL damage. Drones gain an {y:automatic chain gun} that deals {y:6x50%} damage, bouncing to {y:2} enemies.",
 "resonance_disc": "Killing {y:4} enemies in {b:7 seconds} charges the Resonance Disc. The disc launches itself toward a target for {y:300%} base damage {s:(+300% per stack)}, piercing all enemies it doesn't kill, and then explodes for {y:4000%} base damage {s:(+4000% per stack)}. Returns to the user, striking all enemies along the way for {y:300%} base damage {s:(+300% per stack)}.",
 "seed_of_life": "{g:Revive} {b:dead, friendly Survivors} upon activation. {b:Dying} while holding this Equipment {g:returns only you to life}. {g:Reviving} gives {g:3s of invulnerability} and {b:consumes} the equipment.",
 "milky_chrysalis": "Sprout wings and {b:fly for 15 seconds}. Gain {b:+20% movement speed} and {b:boost forwards when jumping} for the duration.",
}
NEW_DESC_PT = {
 "n_kuhana_s_opinion": "Armazena {g:100%} {s:(+100% por stack)} da cura como {g:Energia da Alma}. Quando a {g:Energia da Alma} chegar a {g:10%} da sua {g:vida máxima}, {y:dispara uma caveira} que causa {y:250%} {s:(+250% por stack)} de dano mais uma quantia igual a {y:250%} da sua {g:Energia da Alma}.",
 "spare_drone_parts": "Ganhe o {y:Cel. Droneman}. Drones ganham {y:+25%} {s:(+25% por stack)} de velocidade de ataque e redução de recarga. Drones ganham {y:10%} de chance de disparar um {y:míssil} ao acertar, causando {y:150%} de dano TOTAL. Drones ganham uma {y:metralhadora automática} que causa {y:6x50%} de dano e ricocheteia em {y:2} inimigos.",
 "resonance_disc": "Matar {y:4} inimigos em {b:7 segundos} carrega o Disco de Ressonância. O disco se lança em direção a um alvo causando {y:300%} de dano base {s:(+300% por stack)}, atravessando os inimigos que não matar, e depois explode causando {y:4000%} de dano base {s:(+4000% por stack)}. Retorna ao usuário, atingindo todos os inimigos no caminho com {y:300%} de dano base {s:(+300% por stack)}.",
 "seed_of_life": "{g:Revive} {b:Sobreviventes aliados mortos} ao ser ativada. {b:Morrer} segurando este Equipamento {g:revive somente você}. {g:Reviver} concede {g:3s de invulnerabilidade} e {b:consome} o equipamento.",
 "milky_chrysalis": "Crie asas e {b:voe por 15 segundos}. Ganhe {b:+20% de velocidade de movimento} e {b:impulso para frente ao pular} durante esse tempo.",
}

# ---------- itens novos ----------
# (id, type, dlc, stack, nome_en, nome_pt, desc_en, desc_pt)
HEX_EN = "\\n\\nCan be cleansed at a Hallowed Shrine to reveal a {g:Hallowed} item."
HEX_PT = "\\n\\nPode ser purificado em um Santuário Sagrado para revelar um item {g:Sagrado}."
def page(pt, en): return (f"Unlocks the ritual {en[0]} within the N'tormat. {en[1]}", f"Desbloqueia o ritual {pt[0]} no N'tormat. {pt[1]}")

NEW = []
def add(id, type, dlc, stack, en, pt, den, dpt):
    NEW.append(dict(id=id, type=type, dlc=dlc, stack=stack, en=en, pt=pt, den=den, dpt=dpt))

# Alloyed Collective que faltavam
add("sentry_key","y","alloyedcollective","None","Sentry Key","Chave de Sentinela",
 "Gain {b:+15% move speed}. Can be placed in a Sentry Terminal or used for decryption.",
 "Ganhe {b:+15% de velocidade de movimento}. Pode ser colocada em um Terminal de Sentinela ou usada para descriptografia.")
add("prison_matrix","y","alloyedcollective","None","Prison Matrix","Matriz Prisional",
 "Gain {b:+50% armor}. Can be placed in a Matrix Terminal.",
 "Ganhe {b:+50% de armadura}. Pode ser colocada em um Terminal de Matriz.")
add("encrypted_cerebellum","y","alloyedcollective","","Encrypted Cerebellum","Cerebelo Criptografado",
 "Contains encrypted remnants of the Collective network. Needs to be decrypted before it can be returned.",
 "Contém resquícios criptografados da rede do Coletivo. Precisa ser descriptografado antes de poder ser devolvido.")
add("exposed_cerebellum","y","alloyedcollective","","Exposed Cerebellum","Cerebelo Exposto",
 "A swarming data nexus representing the Collective network. Can be given to a powerful entity.",
 "Um nexo de dados fervilhante que representa a rede do Coletivo. Pode ser entregue a uma entidade poderosa.")
add("quick_fix","m","alloyedcollective","Linear","Quick Fix","Remédio Rápido",
 "Increases {g:bonus health and regeneration gains} by {g:50%} {s:(+15% per stack)}. Does not affect bonuses from leveling up.",
 "Aumenta os {g:ganhos de vida e regeneração bônus} em {g:50%} {s:(+15% por stack)}. Não afeta os bônus de subir de nível.")
add("seared_steak","m","alloyedcollective","Linear","Seared Steak","Bife Selado",
 "Increases {g:maximum health} by {g:50} {s:(+50 per stack)}, plus an additional {g:5%} {s:(+5% per stack)} of your {g:max health}.",
 "Aumenta a {g:vida máxima} em {g:50} {s:(+50 por stack)}, mais {g:5%} {s:(+5% por stack)} adicionais da sua {g:vida máxima}.")
add("hearty_stew","m","alloyedcollective","Linear","Hearty Stew","Ensopado Reforçado",
 "Increases {g:regeneration} by {g:+2.5 HP/s} {s:(+2.5 per stack)}. At full health, your regeneration is added to your {y:base damage}.",
 "Aumenta a {g:regeneração} em {g:+2.5 HP/s} {s:(+2.5 por stack)}. Com a vida cheia, sua regeneração é somada ao seu {y:dano base}.")
add("ultimate_meal","m","alloyedcollective","Linear","Ultimate Meal","Refeição Suprema",
 "At full health, all random effects are rolled {g:+2} {s:(+2 per stack)} extra times for a better outcome.",
 "Com a vida cheia, todos os efeitos aleatórios são sorteados {g:+2} {s:(+2 por stack)} vezes extras em busca de um resultado melhor.")
add("saut_ed_worms","m","alloyedcollective","Linear","Sautéed Worms","Vermes Salteados",
 "On hit, {b:10% chance} to summon a spectral wyrm that seeks out, damages and ignites enemies for {y:500%} {s:(+500% per stack)} TOTAL damage per second for {b:10 seconds}.",
 "Ao acertar, {b:10% de chance} de invocar um wyrm espectral que persegue, fere e incendeia inimigos, causando {y:500%} {s:(+500% por stack)} de dano TOTAL por segundo durante {b:10 segundos}.")

H="hallowedconcepts"
# Sagrados
add("corpse_lily","h",H,"Linear","Corpse Lily","Lírio-Cadáver",
 "Release an {y:expanding cloud of noxious fumes} during the Teleporter event that periodically inflicts stacking {p:Blight} for up to {y:180%} {s:(+60% per team's stack)} damage per second, {b:averaged} among team members. The cloud {b:expands as the event progresses}, growing in size by {b:1%} {s:(+0.15% per stack)} per {b:1%} event charge.",
 "Libera uma {y:nuvem crescente de gases nocivos} durante o evento do Teleportador, que aplica periodicamente {p:Praga} acumulativa de até {y:180%} {s:(+60% por stack da equipe)} de dano por segundo, com {b:média} entre os membros da equipe. A nuvem {b:se expande conforme o evento avança}, crescendo {b:1%} {s:(+0.15% por stack)} a cada {b:1%} de carga do evento.")
add("infernal_mark","h",H,"Linear","Infernal Mark","Marca Infernal",
 "After hitting an enemy with {b:skills} 10 times, {y:stun} and {y:soul-brand} that enemy for {b:5s} {s:(+5s per stack)}. Soul-branded enemies {b:draw attention} and {y:have friendly fire enabled}. Once soul-branding wears off, the target {b:cannot be soul-branded again} for 15 seconds.",
 "Após acertar um inimigo 10 vezes com {b:habilidades}, ele fica {y:atordoado} e com a {y:alma marcada} por {b:5s} {s:(+5s por stack)}. Inimigos marcados {b:chamam atenção} e {y:ficam com fogo amigo ativado}. Quando a marca acaba, o alvo {b:não pode ser marcado de novo} por 15 segundos.")
add("nightmare_demon","h",H,"Linear","Nightmare Demon","Demônio do Pesadelo",
 "{y:20%} chance on hit to haunt an enemy with a {y:Nightmare Demon}. Damaging a haunted enemy charges the demon. Upon reaching a charge of {y:1600%} damage, hitting the demon with any {b:skill} causes it to {y:explode} for {y:600%} {s:(+600% per stack)} base damage and activate all your {y:On-kill} effects.",
 "{y:20%} de chance ao acertar de assombrar um inimigo com um {y:Demônio do Pesadelo}. Causar dano ao inimigo assombrado carrega o demônio. Ao atingir uma carga de {y:1600%} de dano, acertá-lo com qualquer {b:habilidade} faz com que ele {y:exploda}, causando {y:600%} {s:(+600% por stack)} de dano base e ativando todos os seus efeitos {y:ao matar}.")
add("stained_scimitar","h",H,"Linear","Stained Scimitar","Cimitarra Manchada",
 "Gain {g:1%} {s:(+1% per stack)} {g:lifesteal}. {g:Healing 10%} of your {g:maximum health} spawns an {y:orbiting ghost blade} for {b:5s}, up to a {y:maximum} of {y:6} {s:(+6 per stack)}. Each {y:blade} deals {y:100% damage} on impact, plus an additional {y:240%} as {y:bleed} damage. Activating your {b:Secondary skill} fires all {y:blades} forward.",
 "Ganhe {g:1%} {s:(+1% por stack)} de {g:roubo de vida}. {g:Curar 10%} da sua {g:vida máxima} cria uma {y:lâmina fantasma em órbita} por {b:5s}, até o {y:máximo} de {y:6} {s:(+6 por stack)}. Cada {y:lâmina} causa {y:100% de dano} no impacto, mais {y:240%} de dano de {y:sangramento}. Ativar sua {b:habilidade Secundária} dispara todas as {y:lâminas} para frente.")
add("totem_of_avarice","h",H,"Linear","Totem of Avarice","Totem da Avareza",
 "Hits that deal {y:more than 400% damage} also turn enemies within {b:5m} {s:(+5m per stack)} into {y:gold} for {b:5s}. Enemies turned into gold are {y:immobilized} and drop {b:+50%} {s:(+50% per stack)} more gold in the form of treasures. Recharges every {b:10 seconds}.",
 "Acertos que causam {y:mais de 400% de dano} também transformam em {y:ouro} os inimigos em um raio de {b:5m} {s:(+5m por stack)} por {b:5s}. Inimigos transformados ficam {y:imobilizados} e soltam {b:+50%} {s:(+50% por stack)} de ouro na forma de tesouros. Recarrega a cada {b:10 segundos}.")
add("dream_crucible","h",H,"Special","Dream Crucible","Cadinho dos Sonhos",
 "When another item goes on cooldown or is consumed, {b:10%} {s:(+10% per stack)} chance for {g:this item to go on cooldown or be consumed instead}. Dream Crucible cannot restore itself. At the start of each stage, it regenerates.",
 "Quando outro item entra em recarga ou é consumido, há {b:10%} {s:(+10% por stack)} de chance de {g:este item entrar em recarga ou ser consumido no lugar}. O Cadinho dos Sonhos não pode restaurar a si mesmo. No início de cada fase, ele se regenera.")
add("earthbound_vessel","h",H,"Linear","Earthbound Vessel","Receptáculo Terreno",
 "Gain {b:3} {s:(+2 per stack)} extra {b:jumps} that recharge after being grounded for {b:5 seconds} {s:(-25% per stack)}. Each unused jump {g:increases armor} by {g:5}.",
 "Ganhe {b:3} {s:(+2 por stack)} {b:pulos} extras que recarregam após ficar no chão por {b:5 segundos} {s:(-25% por stack)}. Cada pulo não usado {g:aumenta a armadura} em {g:5}.")
add("sanguine_chalice","h",H,"Linear","Sanguine Chalice","Cálice Sanguíneo",
 "{y:10%} chance to {y:bleed} an enemy. Your {y:bleed} damage {g:heals you} for {g:0.5%} {s:(+0.5% per stack)} of your maximum health per tick.",
 "{y:10%} de chance de fazer um inimigo {y:sangrar}. Seu dano de {y:sangramento} {g:cura você} em {g:0.5%} {s:(+0.5% por stack)} da sua vida máxima a cada tique.")
add("ritual_helmet","h",H,"Reciprocal","Ritual Helmet","Elmo Ritual",
 "Sprinting grants a {b:charge} for every {b:10m} {s:(-10% per stack)} traveled, up to a {b:maximum of 10} charges. Once {b:fully charged}, move {b:10%} faster and sprinting grants an additional {b:5%} move speed per second, conjuring a {y:phantasmal skull}. When the skull collides with an enemy, it consumes a charge and deals {y:300%} {s:(+100% per stack)} base damage, {y:scaling with movement speed}.",
 "Correr concede uma {b:carga} a cada {b:10m} {s:(-10% por stack)} percorridos, até o {b:máximo de 10} cargas. Com a {b:carga completa}, mova-se {b:10%} mais rápido, e correr concede mais {b:5%} de velocidade por segundo, conjurando uma {y:caveira fantasmagórica}. Quando a caveira colide com um inimigo, consome uma carga e causa {y:300%} {s:(+100% por stack)} de dano base, {y:que escala com a velocidade de movimento}.")
add("vengeful_spirit","h",H,"Linear","Vengeful Spirit","Espírito Vingativo",
 "Gain {g:1} {s:(+1 per stack)} {g:protective spirit} that absorbs {g:50%} of all damage taken. If the spirit is killed, become {y:vengeful} for the rest of the stage, gaining {y:40%} increased {y:attack speed} and {b:20%} reduced {b:skill cooldowns} for {b:15s} {s:(+15s per stack)} whenever an ally is killed.",
 "Ganhe {g:1} {s:(+1 por stack)} {g:espírito protetor} que absorve {g:50%} de todo o dano recebido. Se o espírito morrer, você fica {y:vingativo} pelo resto da fase, ganhando {y:40%} de {y:velocidade de ataque} e {b:20%} de redução na {b:recarga de habilidades} por {b:15s} {s:(+15s por stack)} sempre que um aliado morrer.")
add("vile_censer","h",H,"Linear","Vile Censer","Turíbulo Vil",
 "Gain a {y:10%} chance on hit to {y:stun}. Hitting a {y:stunned} target with a {b:skill} releases tendrils of black smoke, dealing {y:200%} {s:(+100% per stack)} base damage and {y:chaining to all other enemies} within {b:14m} {s:(+4m per stack)}. This effect can repeat.",
 "Ganhe {y:10%} de chance ao acertar de {y:atordoar}. Acertar um alvo {y:atordoado} com uma {b:habilidade} libera tentáculos de fumaça negra, causando {y:200%} {s:(+100% por stack)} de dano base e {y:se encadeando em todos os outros inimigos} num raio de {b:14m} {s:(+4m por stack)}. Este efeito pode se repetir.")

# Maldições (Hex)
def hx(id, stack, en, pt, den, dpt): add(id,"x",H,stack,en,pt,den+HEX_EN,dpt+HEX_PT)
hx("hex_of_pain","Hyperbolic","Hex of Pain","Maldição da Dor",
 "Reduces your {g:maximum health} by {r:30%} {s:(+30% per stack)}.",
 "Reduz sua {g:vida máxima} em {r:30%} {s:(+30% por stack)}.")
hx("hex_of_ossification","Linear","Hex of Ossification","Maldição da Ossificação",
 "Killing an enemy grants {g:100%} {s:(+100% per stack)} of their maximum health as {g:temporary barrier} to {r:all enemies} within {y:30m} {s:(+15m per stack)}.",
 "Matar um inimigo concede {g:100%} {s:(+100% por stack)} da vida máxima dele como {g:barreira temporária} a {r:todos os inimigos} num raio de {y:30m} {s:(+15m por stack)}.")
hx("hex_of_greed","Linear","Hex of Greed","Maldição da Ganância",
 "Every {b:18 seconds}, {r:share a copy} of {y:1} {s:(+1 per stack)} random item from your inventory with {b:3 enemies}.",
 "A cada {b:18 segundos}, {r:compartilha uma cópia} de {y:1} {s:(+1 por stack)} item aleatório do seu inventário com {b:3 inimigos}.")
hx("hex_of_loss","Linear","Hex of Loss","Maldição da Perda",
 "Every {b:30 seconds}, {r:10%} {s:(+10% per stack)} of the items in your inventory become {r:disabled}.",
 "A cada {b:30 segundos}, {r:10%} {s:(+10% por stack)} dos itens do seu inventário ficam {r:desativados}.")
hx("hex_of_acceleration","Hyperbolic","Hex of Acceleration","Maldição da Aceleração",
 "All ground becomes {r:slippery, hindering movement}. Your acceleration is reduced by {r:40%} {s:(+30% per stack)}.",
 "Todo o chão fica {r:escorregadio, atrapalhando o movimento}. Sua aceleração é reduzida em {r:40%} {s:(+30% por stack)}.")
hx("hex_of_rain","Special","Hex of Rain","Maldição da Chuva",
 "Increases {r:Difficulty} by {r:25%} {s:(+25% per stack)}.",
 "Aumenta a {r:Dificuldade} em {r:25%} {s:(+25% por stack)}.")
hx("hex_of_misfortune","Special","Hex of Misfortune","Maldição do Infortúnio",
 "Activating an interactable has a {b:50%} chance to give {r:1} {s:(+1 per stack)} {r:random debuff}. Shrines of Chance guarantee a {r:random debuff} on failure and none on success.",
 "Ativar um interagível tem {b:50%} de chance de aplicar {r:1} {s:(+1 por stack)} {r:penalidade aleatória}. Santuários da Sorte garantem uma {r:penalidade aleatória} em caso de falha e nenhuma em caso de sucesso.")
hx("hex_of_blindness","Exponential","Hex of Blindness","Maldição da Cegueira",
 "Reduces your vision to {r:100m} {s:(-50% per stack)}.",
 "Reduz sua visão para {r:100m} {s:(-50% por stack)}.")
hx("hex_of_leaping","Linear","Hex of Leaping","Maldição do Salto",
 "Jumping {r:reduces} your jump height by {r:25%}. Your jump height {b:returns gradually} over {b:6s} {s:(+6 per stack)}. Additionally, {r:reduces} the distance you can {r:fall} without taking {r:fall damage}.",
 "Pular {r:reduz} a altura do seu pulo em {r:25%}. A altura {b:volta gradualmente} ao longo de {b:6s} {s:(+6 por stack)}. Além disso, {r:reduz} a distância que você pode {r:cair} sem receber {r:dano de queda}.")
hx("hex_of_patience","Linear","Hex of Patience","Maldição da Paciência",
 "Standing outside of the Teleporter's radius {r:harms you} by {r:1%} of your {r:maximum health}. Every {b:10s} spent outside of the Teleporter {r:multiplies} the damage by {r:12.5%} {s:(+12.5% per stack)}. This effect applies to your allies as well.",
 "Ficar fora do raio do Teleportador {r:fere você} em {r:1%} da sua {r:vida máxima}. A cada {b:10s} fora do Teleportador, o dano é {r:multiplicado} em {r:12.5%} {s:(+12.5% por stack)}. Este efeito também se aplica aos seus aliados.")
hx("hex_of_strife","Linear","Hex of Strife","Maldição da Discórdia",
 "The Teleporter receives {r:1} {s:(+1 per stack)} Shrine of the Mountain effects, {r:without the extra rewards}.",
 "O Teleportador recebe {r:1} {s:(+1 por stack)} efeito(s) do Santuário da Montanha, {r:sem as recompensas extras}.")
hx("hex_of_famine","Hyperbolic","Hex of Famine","Maldição da Fome",
 "All {g:healing} is reduced by {r:40%} {s:(+40% per stack)}.",
 "Toda {g:cura} é reduzida em {r:40%} {s:(+40% por stack)}.")
hx("hex_of_haunting","Reciprocal","Hex of Haunting","Maldição da Assombração",
 "Summons {b:2} {s:(+1 per stack)} {r:Poltergeists} every {b:30} seconds {s:(-25% per stack)} that haunt an {b:interactable}. Haunted interactables float and get thrown towards you, dealing damage.",
 "Invoca {b:2} {s:(+1 por stack)} {r:Poltergeists} a cada {b:30} segundos {s:(-25% por stack)} que assombram um {b:interagível}. Interagíveis assombrados flutuam e são arremessados contra você, causando dano.")
hx("hex_of_mimicry","Reciprocal","Hex of Mimicry","Maldição do Mimetismo",
 "Summons a {r:Mimic} every {b:30} seconds {s:(-10% per stack)}. The Mimic gains a {b:0%} increase to {b:ALL stats} {s:(+10% per stack)}.",
 "Invoca um {r:Mímico} a cada {b:30} segundos {s:(-10% por stack)}. O Mímico ganha {b:0%} de aumento em {b:TODOS os atributos} {s:(+10% por stack)}.")

# Chefe
add("mycelium_cap","y",H,"Linear","Mycelium Cap","Chapéu de Micélio",
 "{b:Nullifies fall damage}. Hitting the ground at a {b:great enough speed} creates {y:3} damaging spore clouds on impact that deal {y:1000%} {s:(+200% per stack)} damage each over {b:10s}.",
 "{b:Anula o dano de queda}. Atingir o chão em {b:velocidade suficiente} cria {y:3} nuvens de esporos no impacto, cada uma causando {y:1000%} {s:(+200% por stack)} de dano ao longo de {b:10s}.")
add("whispering_fragment","y",H,"Linear","Whispering Fragment","Fragmento Sussurrante",
 "Every {y:5} kills, gain a temporary {y:orbiting spirit} that attacks with you up to {b:3} {s:(+1 per stack)} times, firing a projectile that {y:explodes} in an {y:8m} radius for {y:360%} base damage.",
 "A cada {y:5} abates, ganhe um {y:espírito em órbita} temporário que ataca junto com você até {b:3} {s:(+1 por stack)} vezes, disparando um projétil que {y:explode} num raio de {y:8m} causando {y:360%} de dano base.")
add("peace_flower","y",H,"None","Peace Flower","Flor da Paz",
 "During The Wake, these flowers can be picked up and used to heal Soul Conduits, restoring {g:33% of their maximum health} and damaging nearby foes within {y:50m} for {y:2000% damage}.",
 "Durante The Wake, estas flores podem ser colhidas e usadas para curar Condutores de Almas, restaurando {g:33% da vida máxima} deles e causando {y:2000% de dano} a inimigos num raio de {y:50m}.")

# Páginas
def pg(id, en, pt, ben, bpt):
    add(id,"n",H,"",en,pt,f"Unlocks the ritual {en} within the N'tormat. {ben}",f"Desbloqueia o ritual {pt} no N'tormat. {bpt}")
pg("clarity","Clarity","Clareza",
 "Refreshes your skill and equipment cooldowns on use, and grants a {b:75% reduction} for {b:10 seconds}.",
 "Ao usar, reinicia as recargas de habilidades e equipamento e concede {b:75% de redução} por {b:10 segundos}.")
pg("dark_alchemy","Dark Alchemy","Alquimia Sombria",
 "{r:Downgrades} a targeted item to a lesser tier, while also dropping an extra copy.",
 "{r:Rebaixa} o item escolhido para um nível inferior e solta uma cópia extra.")
pg("reincarnation","Reincarnation","Reencarnação",
 "{r:Kills you}. If brought to the right location, allows you to travel to other locations.",
 "{r:Mata você}. Se levado ao lugar certo, permite viajar para outros locais.")
pg("fanatic_summons","Fanatic Summons","Invocação Fanática",
 "Summons 10 {b:Lynx Pups}, who rapidly bite foes for {y:100% damage}.",
 "Invoca 10 {b:Filhotes de Lince}, que mordem rapidamente os inimigos causando {y:100% de dano}.")
pg("purify","Purify","Purificação",
 "Cut the {r:max health} of nearby enemies by {y:50%}. Bosses and strong enemies {r:resist this effect}.",
 "Corta a {r:vida máxima} dos inimigos próximos em {y:50%}. Chefes e inimigos fortes {r:resistem a este efeito}.")
pg("shadow_cloak","Shadow Cloak","Manto das Sombras",
 "Cloak yourself and your allies in shadow for 30 seconds, becoming {b:invisible}, gaining {b:40% movement speed}, and {b:100 armor}.",
 "Envolve você e seus aliados em sombras por 30 segundos, ficando {b:invisíveis} e ganhando {b:40% de velocidade de movimento} e {b:100 de armadura}.")
pg("warp_gate","Warp Gate","Portal de Dobra",
 "Conjures a {b:Warp Gate} that can be used to {y:explosively teleport} to anywhere you can see. On arrival, spatial backlash damages enemies for {y:150% to 15000%} based on distance traveled. Applies {b:Freeze} to enemies you hit. {b:Limited to 4 uses per stage.}",
 "Conjura um {b:Portal de Dobra} que pode ser usado para se {y:teleportar explosivamente} a qualquer lugar que você enxergue. Na chegada, o choque espacial causa {y:150% a 15000%} de dano aos inimigos conforme a distância percorrida. Aplica {b:Congelamento} nos inimigos atingidos. {b:Limitado a 4 usos por fase.}")
add("shredded_page","n",H,"","Shredded Page","Página Rasgada",
 "Does nothing. What did you think would happen?","Não faz nada. O que você achou que ia acontecer?")

# Equipamentos
add("totem_of_sacrifice","l",H,"","Totem of Sacrifice","Totem do Sacrifício",
 "Spawn a temporary {y:Altar of Sacrifice}. Nearby allies receive {r:friendly fire}. After {y:60s}, it distributes rewards that scale based on the number and strength of {y:enemies and allies killed} within its radius. Equipment is {b:consumed} on use.",
 "Cria um {y:Altar do Sacrifício} temporário. Aliados próximos ficam sujeitos a {r:fogo amigo}. Após {y:60s}, ele distribui recompensas que escalam com a quantidade e a força dos {y:inimigos e aliados mortos} dentro do raio. O equipamento é {b:consumido} ao usar.")
add("n_kuhana_s_rebirth","e",H,"","N'kuhana's Rebirth","Renascimento de N'kuhana",
 "Become an Aspect of Death.","Torne-se um Aspecto da Morte.")

NEW_TYPES = {
 "en": {"m":"Meal","h":"Hallowed","x":"Hex","n":"Page"},
 "pt": {"m":"Refeição","h":"Sagrado","x":"Maldição","n":"Página"},
}

def main():
    for lang in ("en","pt"):
        path = ROOT/f"data/items-{lang}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        by = {i["id"]: i for i in data["items"]}
        for id, reps in (FIX_EN if lang=="en" else FIX_PT).items():
            for old, new in reps:
                if old in by[id]["desc"]: by[id]["desc"] = by[id]["desc"].replace(old, new)
                elif new not in by[id]["desc"]: print("AVISO", lang, id, repr(old), by[id]["desc"])
        for id, d in (NEW_DESC_EN if lang=="en" else NEW_DESC_PT).items():
            by[id]["desc"] = mk(d)
        for n in NEW:
            entry = {"id":n["id"],"name":n[lang],"type":n["type"],"dlc":n["dlc"],
                     "icon":f"icons/{n['id']}.webp","stack_type":n["stack"],"desc":mk(n["den" if lang=="en" else "dpt"])}
            if n["id"] in by: by[n["id"]].update(entry)
            else: data["items"].append(entry)
        data["types"].update(NEW_TYPES[lang])
        data["generatedFrom"] = "https://riskofrain2.wiki.gg/wiki/Items"
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
        print(lang, len(data["items"]))

if __name__=="__main__":
    main()
