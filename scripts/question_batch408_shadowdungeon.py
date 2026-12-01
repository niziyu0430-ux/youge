"""《暗影地牢》Steam Windows 正式版独立题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'SHADOWDUN_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("PLATFORM", "Steam 简体商店《暗影地牢》",
           "https://store.steampowered.com/app/4423580/?l=schinese",
           "OO Cat 原生 Windows 单人游戏，2026-08-26 发行。",
           "独立发行本体，商店另挂 Demo；与《暗黑地牢》不同。"),
    source("CLASS", "Steam 官方游戏特色 · 职业与构筑",
           "https://store.steampowered.com/app/4423580/?l=schinese",
           "法师、圣骑士、弓箭手、死灵法师各有天赋分支，法师操控元素，召唤师有骷髅与恶魔召唤，装备技能能与天赋联动。",
           "用正式本体四职业。"),
    source("MUSIC", "Steam 官方游戏特色 · 场景与音轨",
           "https://store.steampowered.com/app/4423580/?l=schinese",
           "神庙、沙漠、闹鬼废墟、地牢、异界分布在主线，画风与原声带均带有上世纪九十年代哥特风格。",
           "只用明确的环境和听感。"),
    source("PROGRESS", "Steam 官方本体清单 · 神殿与储物",
           "https://store.steampowered.com/app/4423580/?l=schinese",
           "本体含祝福神殿、永久性药水、额外背包页和储物仓库；任务物品可解锁背包页。",
           "额外页需通过游戏内任务获得。"),
    source("MAP", "Steam 正式版公告 · 主线地图",
           "https://steamcommunity.com/app/4423580/allnews",
           "Complete Official Version Content 第二节：掉落等级/怪物按地图而定，不随玩家等级，全套正式故事关卡已实装。",
           "不声称回图保留哪一类进度。"),
    source("RIFT", "Steam 正式版公告 · 大秘境与巅峰",
           "https://steamcommunity.com/app/4423580/allnews",
           "正式版公告第三、四、七节：主线后解锁大秘境，有四级难度，秘境有独占符文和打孔石；满 100 级解锁巅峰等级和天赋树。",
           "明确通关或已解锁，避免假定巅峰前后奖励。"),
    source("GEAR", "Steam 正式版公告 · 技能词条与套装",
           "https://steamcommunity.com/app/4423580/allnews",
           "第一、五节：基础、技能等词条，装备可带光环、技能转化、召唤相关能力，套装可改变技能形态。",
           "具体掉落作为条件，不写固定掉落或保证数值。"),
    source("INPUT", "Steam 正式版公告 · 调整与木桩",
           "https://steamcommunity.com/app/4423580/allnews",
           "第九、十二、十三节：自定鼠标指针大小、支持点击移动、属性面板、DPS测试木桩与全局光照设置。",
           "游戏内设置与测试，不用特定平台按键。"),
    source("INVENTORY", "Steam 十月更新 · 分类、收藏、编号",
           "https://steamcommunity.com/app/4423580?l=schinese",
           "第五节：按类自动放入背包或仓库页；收藏保护一键出售和整理时的位置；套件带编号。",
           "题面说明界面或功能已可用。"),
    source("OBJECTS", "Steam 十月更新 · 石头与符文合成台",
           "https://steamcommunity.com/app/4423580?l=schinese",
           "第一、六节：洗炼石对应基础，淬炼石对应负面，混沌石对应技能词条；5个低阶装备技能符文可融合为高阶。",
           "材料已持有，不推算随机回报。"),
    source("SPRITES", "Steam 正式版及十月更新 · 寻宝小精灵",
           "https://steamcommunity.com/app/4423580?l=schinese",
           "十月公告第三节确认充能精灵提供游戏护盾、智慧精灵自动开箱、守护精灵可替死；八月正式版第六节确认拾取与分解。",
           "明确已解锁的精灵或单纯回顾。"),
    source("OPTIONS", "Steam 十月更新 · 秘境卷轴和快捷栏",
           "https://steamcommunity.com/app/4423580?l=schinese",
           "第二、四、七、八节：挑战卷轴、藏宝图、固定间隔首领层、逐技能自动攻击开关和粒子特效级别已发布。",
           "不使用开发路线图中的功能，选项无概率做法。"),
    source("TOWN", "社区攻略 · 第一局实玩",
           "https://www.shadowdungeonguide.site/zh/shadow-dungeon-complete-guide",
           "第一局、第24–33行：迷雾平原、城镇传送圈、小地图、木桩、可在商人处找到用于重置的健忘药水，以及法师雷火方向。",
           "沿用能确认的游戏模块，用通俗名称。", "firsthand"),
]


GROUPS = [
    ("角色起步", "问玩家选角或把技能点投向何处", [
        ("初次选角", "第一次开档，你想从哪个职业起步？",
         [("法师，试试不同元素", "b"), ("死灵法师，带着骷髅走", "r")], "CLASS"),
        ("法师加点", "法师有了新的天赋点，你打算怎么花？",
         [("接着点手熟的雷系", "g"), ("看看火系能玩出什么", "i")], "CLASS TOWN"),
        ("已有构筑的洗点", "在镇上买到了健忘药水，你怎么安排？",
         [("现在洗点，换条天赋路", "i"), ("先留着，把手里这套练顺", "t")], "CLASS TOWN"),
    ]),
    ("主线路上的空档", "看玩家如何在眼下的地图与下个章节间取舍", [
        ("迷雾平原岔口", "走到迷雾平原，你先做哪件事？",
         [("沿着还没走过的方向看看", "w"), ("打开地图认一下路", "navigation_information_review")], "MAP TOWN"),
        ("废墟里的岔路", "废墟有岔路，主线还能往前，你先去哪？",
         [("先看废墟里藏了什么", "w"), ("跟着主线去下一张图", "q")], "MAP MUSIC"),
        ("任务带来扩容", "任务能多开一页背包，你刚好想继续推图。先做什么？",
         [("先去拿背包页", "y"), ("东西先放进仓库，接着推图", "q")], "PROGRESS MAP"),
    ]),
    ("看装备再出门", "看玩家重视当前手感、配套词条还是试用反馈", [
        ("装备送来的新技能", "掉了一件自带技能的新装备，你先怎么处理？",
         [("对照一下现在点的天赋", "b"), ("直接换上，在木桩前试一下", "t")], "GEAR INPUT"),
        ("弥补套件", "拿到当前职业的套装部件，你会怎么处理？",
         [("继续找同套部件试套装效果", "c"), ("先用熟悉的散件，把新部件收好", "b")], "GEAR PROGRESS"),
        ("新装备的数值", "换装备后手感变了，你先查看哪里？",
         [("打开角色面板看看属性", "management_status_review"), ("去木桩前练几轮熟悉手感", "t")], "GEAR INPUT"),
    ]),
    ("战利品占满背包", "问玩家怎样避免丢好物或让整理更快", [
        ("一键整理前", "新版背包快满了，里面有两件想留的装备。先怎么做？",
         [("先点收藏，再整理这一页", "y"), ("先把那两件挪进仓库", "c")], "INVENTORY PROGRESS"),
        ("进秘境前分好页", "新版背包还有几页空着，你想怎么用？",
         [("设一页专收符文", "y"), ("都留空，回城再分", "pace_flexible")], "INVENTORY RIFT"),
        ("两件相似的套装", "两件套装部件颜色相似，你先看什么？",
         [("看右上角套装编号", "management_status_review"), ("看哪件技能更合现在的打法", "b")], "GEAR INVENTORY"),
    ]),
    ("城镇里的准备", "问玩家愿意把有限的材料和时间投到哪里", [
        ("两种石头都在", "手里有洗炼石和混沌石，你想先动哪一项？",
         [("先换装备的基础属性", "g"), ("先试新技能词条", "i")], "OBJECTS"),
        ("符文合成台", "手里凑够了五个低阶装备技能符文，你会怎么处理？",
         [("合成高阶的看看", "b"), ("先留着，给几套装备试配", "c")], "OBJECTS RIFT"),
        ("经过祝福神殿", "路上遇到祝福神殿，你原本正往下张图走。怎么办？",
         [("停一下，看看能拿到什么祝福", "w"), ("先推主线，下次再看看神殿", "q")], "PROGRESS MAP"),
    ]),
    ("调成自己顺手的画面", "观察玩家会调整呈现、控制还是节奏", [
        ("指针不够好找", "地牢里一忙就找不着鼠标，你先调什么？",
         [("把指针放大一点", "management_status_review"), ("把场景光照调亮，试试好不好找", "t")], "INPUT"),
        ("法术画面太热闹", "新版特效太多，有点看不清场地。你先怎么调？",
         [("降低粒子特效量", "management_status_review"), ("留着特效，先试调场景光照", "a")], "OPTIONS INPUT"),
        ("快捷栏的自动开关", "新版技能栏里常用招和偶尔用的招放在一起。怎么设？",
         [("常用招自动，其余手动", "y"), ("都留手动，自己选施放时机", "t")], "OPTIONS"),
    ]),
    ("难度和地图玩法", "看重复练习、立新目标或优先看新内容的倾向", [
        ("初开大秘境", "通关刚解锁大秘境，你想怎么试？",
         [("从普通开始，先看一层的节奏", "t"), ("试大师，看看能走到哪", "k")], "RIFT"),
        ("两张秘境入场券", "包里有恶魔挑战卷轴和藏宝图，你先开哪个？",
         [("开藏宝图，去收宝箱", "c"), ("用恶魔挑战卷轴，试大师首领", "k")], "OPTIONS"),
        ("旧地图与主线新图", "主线开了新图，刚离开的图还没搜完。你先去哪？",
         [("回旧图，搜没看过的角落", "w"), ("进新图，先看看下一段旅程", "s")], "MAP MUSIC"),
    ]),
    ("寻宝精灵与拾取", "问玩家如何对待地图里的常规战利品", [
        ("两种小精灵", "充能和智慧小精灵都已解锁，你带谁？",
         [("带充能，隔一会儿就有护盾", "y"), ("带智慧，经过宝箱省一次停步", "pace_flexible")], "SPRITES"),
        ("精灵帮忙清杂装", "有寻宝精灵帮忙，地上还留着几件不用的装备。你怎么选？",
         [("交给精灵分解成金币", "y"), ("自己一件件看完再处理", "c")], "SPRITES"),
        ("装不下的掉落", "背包装不下了，手头几件装备还没看词条。你先做什么？",
         [("先把包里的备用装送进仓库", "c"), ("当场比词条，腾位给能用上的", "b")], "GEAR PROGRESS"),
    ]),
    ("记住的地方", "从场景和音效回看玩家记住世界的方式", [
        ("神庙沙漠的印象", "回想神庙和沙漠，你更记得哪个画面？",
         [("一下安静下来的神庙", "h"), ("从幽暗处走进开阔沙漠", "w")], "MUSIC"),
        ("地牢里的原声", "回想阴暗地牢里那段路，你还记得什么？",
         [("哥特味很重的那段配乐", "a"), ("技能声和背景音突然叠起来的紧张感", "r")], "MUSIC"),
        ("废墟或异界", "废墟和异界里，哪种体验更想再来一次？",
         [("在废墟里东看西看，找遗物", "c"), ("第一次进异界，什么都没见过", "w")], "MUSIC"),
    ]),
    ("玩出了自己的角色", "回看玩家偏爱成型、个性还是反常组合", [
        ("死灵带队", "如果玩过死灵，你喜欢他哪一点？",
         [("旁边总跟着一群召唤物", "r"), ("召唤技能和装备拼成一套的感觉", "b")], "CLASS GEAR"),
        ("套装改了技能形态", "套装让技能换了样子，你更喜欢它带来的什么？",
         [("熟悉的技能看起来全变了", "a"), ("原来想不到的搭配现在能用了", "i")], "GEAR"),
        ("属性面板上的变化", "换装时，什么时候最有成就感？",
         [("终于补上一直欠缺的那项属性", "g"), ("原来的流派跟新词条接上了", "b")], "INPUT GEAR"),
    ]),
    ("练度与阶段感", "回看玩家把何种变化记作进展", [
        ("主线终点", "回想自己推进主线时，你最盼着哪一刻？",
         [("又开一张新图，能看看下一章", "s"), ("新技能点到手，角色更顺手了", "g")], "MAP CLASS"),
        ("开始点巅峰", "到了100级开巅峰后，哪件事让你想接着玩？",
         [("给熟悉的角色再点一轮天赋", "g"), ("拿大秘境试试人物现在能到哪", "k")], "RIFT"),
        ("秘境的路标", "新版大秘境里，什么最容易让你再往下一层走？",
         [("快到有首领的层，想打完再歇", "k"), ("刚捡到合用的符文，想带着试试", "f")], "RIFT OPTIONS"),
    ]),
    ("收获留下什么", "看玩家对物件、成长与回忆的不同重视", [
        ("旧档的装备", "打开一个搁了很久的角色，你最想看什么？",
         [("以前专门留下的几件老装备", "c"), ("自己当初把天赋点成什么样", "game_recording")], "GEAR CLASS"),
        ("背包终于分好", "玩到东西多得要分仓后，哪种整理最痛快？",
         [("把乱散的东西分成一页一页", "y"), ("翻到一件以为早就卖掉的传奇", "c")], "PROGRESS INVENTORY"),
        ("一路遇上的祝福", "回想那些祝福神殿和稀有永久药水，你更记得什么？",
         [("哪个地方碰上的神殿", "w"), ("角色吃到永久增益那一下", "g")], "PROGRESS MUSIC"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SHADOWDUNS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SHADOWDUN_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="选项反映玩家在这段游戏里的偏好。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="shadowdungeonsteam", title="暗影地牢", game_ids=["steam-4423580"],
    scope="OO Cat 的 Shadow Dungeon（steam-4423580）单人 Windows 正式本体。秘境、巅峰及十月更新新增功能均由题面给出对应情境。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "官方 Steam 的简体名为《暗影地牢》。英文名 Shadow Dungeon。2026年8月26日发行，原生 Windows 单人。",
        "内容对照正式版公告和 2026年10月已落实更新。非必经的后期、预先持有道具或特定版本情境均有同题位替换。",
    ],
    modes=[dict(id='default', label="暗影地牢 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
