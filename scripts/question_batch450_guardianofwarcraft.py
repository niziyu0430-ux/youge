"""守卫魔兽 Steam Windows 正式本体逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'GUARDIANOFWARCRAFT_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "长生 Steam 简中正式本体",
           "https://store.steampowered.com/app/1533560/Guardian_of_Warcraft/?l=schinese",
           "2021 年正式单人 Windows；魔兽遇到异界门，玩家随史莱姆皇迁徙或防守，收集灵魂用于召唤和搭配虚构塔防单位，防守中升级。",
           "Steam App 1533560"),
    source("NEWS", "长生 Steam 1.x–3.x 正式提交公告",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1533560&count=30&maxlength=0&feeds=steam_community_announcements",
           "3.0.0 改俯视与场景交互，确认游戏装备箱；3.0.1 蜘蛛女王跟随、道具掉落；3.0.2 调整 NPC 灵魂和技能；1.x 确认一关帮助、音效、结果页返回。",
           "不使用过时价格、概率、控制台或旧保存操作"),
    source("FOLLOWS", "长生 Steam 同 App 社区正式 3.x 公告",
           "https://steamcommunity.com/app/1533560",
           "3.0.1 增加蜘蛛女王随玩家，3.0.2 调整人物技能与 NPC 灵魂，3.0.3 更新虚构装备效果。",
           "同 App 3.x 官方通告和历史体验"),
    source("FOREST", "长生 3.x 森林、史莱姆皇与早期面板图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1533560/ss_c3aec4916cb16436f79db6f9273516977c64a512.1920x1080.jpg?t=1659260969",
           "低等级俯视面板，树草、戴皇冠的蓝色史莱姆皇、底栏红色生命、蓝色灵魂、召唤小图标。",
           "正式商店实机"),
    source("GATE", "长生 大门与蓝色虚构效果实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1533560/ss_74d3db67a95e0d85cef59b5a64029f3251f6ea1e.1920x1080.jpg?t=1659260969",
           "俯视的暗色大门、左侧蓝色旋涡、魔兽聚在门前，底栏蓝色灵魂增加反馈。",
           "正式商店实机，未推断效果来源或实用攻击方法"),
    source("PILLAR", "长生 石柱和绿色数值实机",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1533560/ss_ed334c37839dbb44badc13ed5eab68d15473de5f.1920x1080.jpg?t=1659260969",
           "石柱房、亮绿色圆面效果和绿色数字，场边可见罐。",
           "正式商店实机，只做可见视觉描述"),
    source("WOOD", "长生 林地发光物件实际截图",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1533560/ss_185f055304572556feb4cc10c875dc35723f3e1f.1920x1080.jpg?t=1659260969",
           "低等级场景、斜坡树林、金色发光方形物件和底栏；用于早期地图观察。",
           "正式商店实机，发光物件不指定掉落"),
    source("PAST", "长生正式 2.x 更新原文",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1533560&count=30&maxlength=0&feeds=steam_community_announcements",
           "2.0 公开法杖拾取描述、寒冰池视觉改为冰泉、曾加入刀塔；2.0.1 参天树妖，2.0.2 治疗史莱姆和第25关。",
           "只用于写明 2.x 已玩过的历史情境，不承诺后续布局或数据"),
]


GROUPS = [
    ("arrival", "首次在场景中决定先确认哪一处", [
        ("rightforest", "森林开局看到皇冠史莱姆。你先做什么？",
         [("跟着它走，先弄清它要去哪", "navigation_information_review"), ("看屏幕底栏，认一下现在能召唤什么", "p")], "FOREST"),
        ("forestshine", "路旁林子里有个发光物件。眼前暂时没拦路，你会？",
         [("走近，看它是什么", "w"), ("继续跟史莱姆皇，等路过再看", "q")], "WOOD"),
        ("firsthelp", "旧版第一关刚出现帮助页。你接下来怎么做？",
         [("看完灵魂和召唤说明再走", "p"), ("先试最早一段，按画面上手", "t")], "NEWS"),
    ]),
    ("soulchoice", "把虚构灵魂分给喜欢的玩法", [
        ("earlyreserve", "灵魂只够做一件事。你会召唤一种魔兽，还是先放一个游戏设施？",
         [("先召唤，看看新同伴会做什么", "r"), ("先用设施，看看这处画面会怎样变", "y")], "STORE"),
        ("bluenumber", "底栏蓝色数变多了。你接下来怎么安排？",
         [("直接试一个现在付得起的召唤", "i"), ("攒起来，留给后面更想用的", "g")], "FOREST"),
        ("revise", "手里又有一些灵魂，但已经有了几只常用魔兽。你怎么用？",
         [("再添一种没搭过的魔兽", "b"), ("留给下一段可能用上的塔防设施", "y")], "STORE"),
    ]),
    ("followking", "在迁徙和保护目标之间随时读游戏提示", [
        ("kingmoving", "史莱姆皇开始往前迁徙。你第一眼看哪里？",
         [("看它头上的名字，别跟丢", "navigation_information_review"), ("看前面树边能不能绕过去", "w")], "FOREST"),
        ("pausepoint", "史莱姆皇在一处停下，前面是新场景。你先做什么？",
         [("继续跟着它，等下一波开始", "q"), ("趁停下看看脚边有哪种互动", "w")], "STORE"),
        ("greenheals", "石柱间亮起绿色圆形效果。你会先看哪儿？",
         [("看谁的上方跳出绿字", "f"), ("先找自己的位置和圆边在哪", "navigation_information_review")], "PILLAR"),
    ]),
    ("companions", "根据真实的伙伴或召唤作取舍", [
        ("spider", "3.x 里蜘蛛女王跟上来。你会怎样走下一段？",
         [("试着多走几步，看看它一路怎么跟", "r"), ("照常去找史莱姆皇，走自己熟悉的路", "q")], "FOLLOWS"),
        ("twohelpers", "召唤页有两类你都没用过的魔兽。先试哪种？",
         [("先试外形最想看的那种", "a"), ("先看两项的说明，再选想搭的", "b")], "STORE"),
        ("treeorice", "玩过 2.x 时，准备试参天树妖或寒冰池。你先选哪个玩法？",
         [("试树妖，想看召唤后它在场上的样子", "r"), ("试寒冰池，看看动画怎样铺开", "a")], "PAST"),
    ]),
    ("interact", "探索游戏场景物件和早期选项", [
        ("crate", "3.x 发现一个可开的装备箱。你会？",
         [("先打开，看看能换到哪种游戏道具", "c"), ("继续当前一波，等有空再看一眼", "q")], "NEWS"),
        ("potlook", "刚进石柱房，看见靠柱有几只罐子。你更想做什么？",
         [("沿柱转一转，看房子另一面", "w"), ("先看底栏接下来能用的召唤", "b")], "PILLAR"),
        ("staffread", "旧版刚捡到法杖弹出说明。你会怎么处理？",
         [("把描述读完，认一认它的用处", "p"), ("把这项留着，下一幕自己感受", "f")], "PAST"),
    ]),
    ("panel", "从当前游戏面板决定先看什么", [
        ("redblue", "早期底栏两端一个红数一个蓝数。你先看谁？",
         [("红数，看看自己的生命还剩多少", "management_status_review"), ("蓝数，看看灵魂够不够召唤", "b")], "FOREST"),
        ("upyou", "已经跟完一波，玩家等级刚变化。你接下来会？",
         [("看看等级变化后玩法有什么不同", "g"), ("继续走，关注史莱姆皇下一处停哪", "q")], "STORE"),
        ("popupblue", "大门那边蓝色数值刚跳了一下。下一步先看什么？",
         [("回头确认刚才加了什么", "f"), ("注意新一波从屏幕哪边出来", "navigation_information_review")], "GATE"),
    ]),
    ("pacing", "安排自己想玩的下一段", [
        ("onewave", "刚过第一波，你想把这一关怎么接下去？",
         [("按原来召唤组合再玩一波，练熟面板", "t"), ("下次用没试过的一种，比较手感", "i")], "STORE"),
        ("afterround", "结算出现在面前，页面有返回首页。下一步做什么？",
         [("回首页，再选想挑战的关卡", "q"), ("停一下，把刚才的结果看完", "management_status_review")], "NEWS"),
        ("twentyfive", "旧版开到第25关，当时怎么花下一局？",
         [("试新关，看看新的场地", "w"), ("再跑刚才的一关，先熟悉原有搭配", "t")], "PAST"),
    ]),
    ("screenread", "在光效或路线之间分配注意力", [
        ("doorblue", "门旁一团蓝色旋涡升起来。你先注意哪里？",
         [("看它的形状和颜色变化", "a"), ("回到画面中央，找自己的魔兽", "navigation_information_review")], "GATE"),
        ("kingcorner", "皇冠旁边还有绿树和草丛。游戏刚开始，你先看哪块？",
         [("看史莱姆皇往哪条路移", "navigation_information_review"), ("看看草边有没有之前漏看到的东西", "w")], "FOREST"),
        ("oldice", "2.x 刚看到寒冰池换成冰泉效果。你会先做什么？",
         [("停一下，观察冰泉怎样出现", "a"), ("继续这一回合，让效果自己跑起来", "f")], "PAST"),
    ]),
    ("rememberstory", "回顾史莱姆皇和队伍的独特点", [
        ("crownmemory", "第一次认出史莱姆皇，什么让你记住它？",
         [("蓝身体上戴了顶金皇冠", "a"), ("看着它走，才发现这一趟是在迁徙", "s")], "FOREST"),
        ("spidermemory", "回想蜘蛛女王跟着自己的时候，最有感觉的是什么？",
         [("它始终跟着，像有个固定同伴", "r"), ("多一只魔兽后整片场景看起来不一样", "a")], "FOLLOWS"),
        ("throughgate", "想起魔兽为什么要迁徙，你最记得哪一部分？",
         [("异界门开了，整个世界被打乱", "s"), ("那只史莱姆皇要带队继续走", "r")], "STORE"),
    ]),
    ("rememberart", "回顾两处真实场景的视觉", [
        ("woodmemory", "想起那段森林，你先想到什么？",
         [("树林里发着暖光的东西", "a"), ("转过树后才看清的地形", "w")], "WOOD"),
        ("pillarlook", "回想石柱房，什么留在脑子里？",
         [("柱子下的光影", "a"), ("绿色圆和跳字出现在同一片地面", "f")], "PILLAR"),
        ("gatepicture", "大门已经经过了，你更想回看什么？",
         [("画面左边升起的蓝色旋涡", "a"), ("史莱姆皇到下一段的脚步", "s")], "GATE"),
    ]),
    ("rememberoutcome", "回想灵魂增长或自己养成时的具体感受", [
        ("firstsummon", "第一回用灵魂召唤，什么让你觉得值？",
         [("准备的东西真的出现在场上", "b"), ("第一次看到新的魔兽是什么样", "r")], "STORE"),
        ("soulfeedback", "收集到一批灵魂之后，你更记得什么？",
         [("蓝色读数一下多起来", "f"), ("终于能试刚才舍不得用的另一项", "g")], "GATE"),
        ("firstlevel", "第一次看到等级上涨，你更喜欢哪种进步？",
         [("越来越会用底下那一排按钮", "t"), ("这场能带的魔兽慢慢多起来", "g")], "STORE"),
    ]),
    ("rememberlater", "回顾还想再玩一波的原因", [
        ("corewhy", "回想护住史莱姆皇的普通一波，你更想重来哪部分？",
         [("跟着它一路看新的场景", "w"), ("换一套召唤和设施试试", "i")], "STORE"),
        ("soundplace", "回想旧版第一次摆下一个游戏设施，什么留下的印象更深？",
         [("放下去听见一声提示", "a"), ("从画面上看到选好的那处发生变化", "f")], "NEWS"),
        ("viewdifference", "第一次玩到俯视版时，什么变化最明显？",
         [("林地和附近的魔兽能一块看见", "navigation_information_review"), ("镜头一下子把场景变得像个缩小的世界", "a")], "NEWS"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'GUARDIANOFWARCRAFTS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'GUARDIANOFWARCRAFT_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="仅 Steam App 1533560 独立游戏。避开真实陷阱制作、伤害方法和同类游戏机制。旧版拍摄角度、法杖和怪物数值不套到 3.x。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="guardianofwarcraftsteam", title="守卫魔兽-Guardian of Warcraft", game_ids=["steam-1533560"],
    scope="长生开发的 Steam 简中 Windows 单人本体，以史莱姆皇迁徙、灵魂作虚构资源、召唤面板及 3.x 已公开内容为主；清楚限定历史 2.x 项。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "早期场景、常规队伍和画面可替换到对应题位；无首通检查、在线或外接内容要求。",
        "现版未尝试在本地运行，原生 PC 和玩法由开发者商店、正式公告、实机屏幕共同核验。",
    ],
    modes=[dict(id='default', label="守卫魔兽-Guardian of Warcraft · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
