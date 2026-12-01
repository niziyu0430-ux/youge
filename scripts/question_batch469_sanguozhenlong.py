"""Three Kingdoms True Dragon, released Windows version and the shipped first four chapters.."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'SANGUOZHENLONG_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("CN", "怪侠一枝梅的 Steam 简中正式产品页",
           "https://store.steampowered.com/app/2288210/_/?l=schinese",
           "简中单人正式发售；游戏装备、坐骑、人物魂匣和法术学习；Windows 系统要求。",
           "只取已发售本体"),
    source("WORLD", "怪侠一枝梅 Steam 正式介绍长版·城镇互动",
           "https://store.steampowered.com/app/2288210?l=tchinese",
           "初村客栈、井可捞物、动物互动、雪地脚印、张飞宅画作及旁人家中药方。",
           "仅取正式版本的手工情境"),
    source("STORY", "怪侠一枝梅 Steam 正式介绍长版·前段剧情",
           "https://store.steampowered.com/app/2288210/?curator_clanid=33733750&l=tchinese",
           "楼桑村村民送行、桃园结义、张飞宅宴席、幽州刘焉封赏及安喜县辞官。",
           "题面只取原作改编中的已发行部分"),
    source("PATCH", "开发者 Steam 发布与补丁说明",
           "https://steamcommunity.com/app/2288210/allnews/",
           "4.4.0 到第四章上篇结束；已实装编队、副将星级和人物立绘更新，装备系统或无幻城等只用正式可查的内容。",
           "只采用现有 UI，不许诺预告的章节"),
    source("PLAYER", "原生 PC 游戏开篇实录",
           "https://www.youtube.com/watch?v=Wu-jgyLfijE",
           "正式产品的开篇楼桑村和初期人物、室内外像素地图。",
           "参考开场场景，不取手机移植", "firsthand"),
    source("OATH", "正式截图·桃园",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2288210/16186c6f4cf74fd4ebb0cc942ea37813c82e72e9/ss_16186c6f4cf74fd4ebb0cc942ea37813c82e72e9.1920x1080.jpg?t=1780807440",
           "桃树、雪地、像素人物和刘关张大幅角色过场同屏。",
           "开发商的 Windows 正式实装画面"),
    source("ZHAO", "正式截图·赵云技能页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2288210/0f8866b9c6a7f909707859f1a1ea4f9003b9a8c9/ss_0f8866b9c6a7f909707859f1a1ea4f9003b9a8c9.1920x1080.jpg?t=1780807440",
           "技能书界面、人物立绘、技能类型和说明。",
           "开发商的 Windows 正式实装画面"),
    source("ZHANG", "正式截图·张家三人过场",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2288210/ce4d2e257d33a37f1f8ffe3a7de86f09f70598e2/ss_ce4d2e257d33a37f1f8ffe3a7de86f09f70598e2.1920x1080.jpg?t=1780807440",
           "张角、张宝和张梁同框，各有名签与造型。",
           "开发商的 Windows 正式实装画面"),
    source("MENU", "正式截图·人物菜单",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2288210/2725e33610c55c5f28af58820da6c23df86f719c/ss_2725e33610c55c5f28af58820da6c23df86f719c.1920x1080.jpg?t=1780807440",
           "人物卡片与星级，底部有道具、技能、装备、状态、编队、任务、设置、存档和招募。",
           "开发商的 Windows 正式实装画面"),
    source("FACES", "正式截图·吕布状态页",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2288210/17a47e0bd0ef99b7fd833a73f8a841fceea19fc0/ss_17a47e0bd0ef99b7fd833a73f8a841fceea19fc0.1920x1080.jpg?t=1780807440",
           "人物有单页立绘、经验和属性与技能分区。",
           "开发商的 Windows 正式实装画面"),
    source("SAVE", "正式截图·主菜单",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2288210/42629acc53bf5bd96bc81ded8e28435ad71a78e4/ss_42629acc53bf5bd96bc81ded8e28435ad71a78e4.1920x1080.jpg?t=1780807440",
           "队列人物卡、页面有任务、设置、存档等入口。",
           "开发商的 Windows 正式实装画面"),
]


GROUPS = [
    ("村里还有什么", "选择早期城镇内外要先看的细节", [
        ("张飞家的画", "进张飞家看到画作，剧情也能继续。你先做什么？",
         [("停一下看看画，想知道他平时还有什么爱好", "r"), ("先去见人，回来有机会再看", "q")], "WORLD"),
        ("井和小动物", "经过村里的水井，又看见一只鸡。你先去哪个？",
         [("去碰水井，看看能不能捞出东西", "c"), ("去跟鸡互动，看看村里会出什么小事", "w")], "WORLD"),
        ("屋内有药方", "进一户人家看到药方，你会停下来吗？",
         [("看药方，想知道这家人平时怎么照顾他", "s"), ("先回街上，想多看看这一带的房子", "w")], "WORLD"),
    ]),
    ("跟着谁把故事看完", "选择对话和剧情推进节奏", [
        ("刚见到关羽", "关羽出场后还有他自己的故事，你怎么接着玩？",
         [("慢点看，想知道他怎么会和刘备走到一起", "r"), ("把它顺着打过去，想赶快看到三人结义", "q")], "STORY"),
        ("桃园后张宅", "桃园结义后要去张飞家开宴。你这段会怎么走？",
         [("接着看宴席，想看看三人坐到一起的样子", "s"), ("去宅里看看各处，再跟上宴席", "w")], "STORY"),
        ("村口告别", "准备离开楼桑村，村民来送别。你先做什么？",
         [("把送别这段看完，记住谁来送我", "r"), ("接着往外走，想看村外第一站", "w")], "STORY"),
    ]),
    ("人物面板先看什么", "留意表情和能力设定", [
        ("赵云的技能书", "打开赵云的技能页，你会先看哪部分？",
         [("翻左边的技能说明，想明白这一页新增了什么", "navigation_information_review"), ("先看银甲立绘，这个赵云我想认清楚", "a")], "ZHAO"),
        ("刚入队的人", "新面孔出现在人物卡里，你会先去哪一栏？",
         [("翻状态，看看他和其他人的面板有什么不同", "management_status_review"), ("直接点编队，让新人物跟着走走看", "i")], "MENU"),
        ("状态页图标", "单独打开一位武将的状态页，你第一眼会看什么？",
         [("先读这位的经验条，看看练到哪了", "g"), ("先看看全身造型和技能图标长什么样", "a")], "FACES"),
    ]),
    ("装备菜单里有两个答案", "给人物安排已在游戏内拿到的物品", [
        ("饰品两样", "两件饰品都能戴，一件数值高一件有被动。你怎么挑？",
         [("先试有被动的，想看看能给这个人添什么", "b"), ("先戴数值高的，当前这套用起来更熟", "management_status_review")], "CN"),
        ("魂匣新收", "刚拿到新人物魂匣，你现在会怎么用？",
         [("挑人装备试试，看看技能栏变了什么", "i"), ("先把它收进物品栏，留给更适合的人", "c")], "CN"),
        ("装备刚换", "装备找齐一套，主菜单还开着。你先做哪件？",
         [("先看状态页，读一读换完后的数字", "f"), ("再开装备，看看还有哪栏能搭得更顺", "b")], "MENU"),
    ]),
    ("养成先花时间在哪", "安排法术、坐骑或队员的成长", [
        ("法术谁来练", "拿到一本五行法术，队里有人能学。你想怎么安排？",
         [("交给现在常带的人，想尽快知道它的手感", "t"), ("先留着，给正准备慢慢练的那个人", "g")], "CN"),
        ("白鬃马进阶", "白鬃马开始能进阶，你更想先干什么？",
         [("顺着它进阶，想看以后会变成什么样", "g"), ("先在现在的阶段用一阵，想多认认这匹马", "r")], "CN"),
        ("编队两个位置", "想让一位新同伴跟队，你打开了编队。你会怎么安排？",
         [("先放进常用的队，陪我接着走剧情", "r"), ("先试一份不同的编队，留着慢慢调", "b")], "PATCH"),
    ]),
    ("游戏的这一晚玩多久", "把游戏时间花在进度、回味或休息", [
        ("雪路跟人走", "走到雪地发现主角脚下有印子。你会怎么做？",
         [("绕一小圈看看脚印，觉得就这点也挺好玩", "a"), ("继续赶路，想看雪地另一边接到哪里", "w")], "WORLD"),
        ("楼桑村客栈", "还没出楼桑村，要不要先进旅店免费歇一歇？",
         [("现在进去歇一下，想把村里慢慢逛完", "h"), ("接着走，今天只想推开头的剧情", "q")], "WORLD"),
        ("安喜县剧情后", "安喜县那段快结束了，你准备怎么收尾？",
         [("把辞官后的剧情接着看下去", "s"), ("先找个地方存个档，今天记在这一段", "game_recording")], "STORY"),
    ]),
    ("收集留下还是立刻玩", "为道具和到手的内容设一个优先级", [
        ("村里捞出的东西", "从井里多捞出一件道具，你先做什么？",
         [("翻道具看名字和用途，先认出来", "navigation_information_review"), ("继续在村里找类似的小互动", "w")], "WORLD"),
        ("武将成为伙伴", "刚收下一个野外遇到的武将。你怎么开始用？",
         [("先放进队里，看看队伍卡片有了什么变化", "r"), ("先让他留在名单里，原班人马接着走", "c")], "CN"),
        ("饰品效果读懂", "得到一件带被动的新饰品，你先去哪儿？",
         [("打开装备试上一件，看看页面怎么变", "b"), ("翻道具读一下，记住能给谁用再安排", "navigation_information_review")], "CN"),
    ]),
    ("离开界面之前", "选择回到地图或保存", [
        ("镇里还有一户", "新镇子还有一间屋没进，主线也在等。你去哪边？",
         [("进屋看看有没有一小段自己的故事", "w"), ("先去主线约好的地方，回头有空再逛", "q")], "WORLD"),
        ("初期暂停", "村庄里玩到一半，今天时间快到了。你先做哪个？",
         [("开存档，把目前进度记下来", "game_recording"), ("把眼前的角色说完，等这段结束再停", "s")], "SAVE"),
        ("刚学到法术", "人物刚学会新法术，你想接着做什么？",
         [("先进技能菜单看看法术说明", "navigation_information_review"), ("把手头的任务继续做，等走到合适的地方再用", "q")], "CN"),
    ]),
    ("谁给我留下什么", "回忆这版改编的角色印象", [
        ("张飞另一面", "隔一阵回想张飞，你反而更记得哪一面？",
         [("在家里留着画作的他", "r"), ("结义之后把朋友都请来家里的他", "o")], "STORY"),
        ("刘焉殿中封赏", "回想幽州那次上殿，你更记得什么？",
         [("刘备他们终于被人正式看见的那段戏", "r"), ("刚打完一段，又接到下一程的那种推进感", "s")], "STORY"),
        ("楼桑村有人送", "走出楼桑村之前，什么会让你记得这段？",
         [("有熟人赶来为主角送行", "r"), ("从村里走向外面的地方，故事才打开", "w")], "STORY"),
    ]),
    ("什么画面最像这作", "回顾具体美术设计", [
        ("雪里的桃园", "桃园结义那幕，你最容易记住哪一处？",
         [("白地上排成一圈的桃树和小人", "a"), ("三人立绘一起出来时，知道这几位要同行了", "s")], "OATH"),
        ("三张名签", "回想张角、张宝、张梁同框，你更留意什么？",
         [("三个人都用金色，但一眼能认出谁是谁", "a"), ("三位名字同时出来，终于把关系对上", "s")], "ZHANG"),
        ("从队列到整身像", "看人物界面时，你偏爱哪种画面？",
         [("并排的卡片，一眼看出谁跟谁待在一起", "r"), ("翻开一个人的整身立绘，看服装和配色", "a")], "MENU"),
    ]),
    ("成长带来的乐趣", "回顾本作系统最让自己满意的感受", [
        ("法术不再是刚学的", "一个法术用久了升了级，你满足在哪？",
         [("发现一直在用它，突然多出了一段成长", "g"), ("自己渐渐知道什么时候点它更顺", "t")], "CN"),
        ("第一匹马", "如果记得游戏里第一匹用熟的马，更可能是什么？",
         [("看它从普通名字换成新的进阶名", "g"), ("哪次进菜单都还舍不得换掉它", "r")], "CN"),
        ("特殊饰物", "回想拿过的饰品，你偏爱哪一点？",
         [("平常一套装备，换一个饰品就能有新被动", "b"), ("物品名字记得住，像是这一路捡来的纪念", "c")], "CN"),
    ]),
    ("为什么记得一幕", "回顾下次愿意回来的理由", [
        ("新镇各自不一样", "回想第一次出村进城，最想再看哪类东西？",
         [("各地不一样的房子和街道", "a"), ("藏在屋子里、错过就不知道的小互动", "w")], "WORLD"),
        ("另一张队伍卡片", "如果重开一次，你会为什么再玩一段？",
         [("想收没遇见过的伙伴，看看卡片上的他", "c"), ("想慢慢跟刘关张的几段早期故事再走一遍", "s")], "STORY"),
        ("角色技能有自己的样子", "想起角色的专属技能，你最想在下次留意什么？",
         [("技能和他的人设能不能对得上", "r"), ("同一个属性面板还能试出什么组合", "b")], "CN"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SANGUOZHENLONGS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SANGUOZHENLONG_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="2024 年 4 月 23 日结束抢先体验。商店的五丈原是长线故事范围，官方 4.4.0 公告确认只进展至第四章上篇完。游戏虚构选择之外不涉及真实战法或付费抽取。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="sanguozhenlongsteam", title="三国真龙传", game_ids=["steam-2288210"],
    scope="Steam 2288210 原生 Windows 简中正式单人版。题目围绕楼桑村起的已发行章节、屋内外互动、装备与队员菜单。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "首章乡村与章间菜单是优先替换。游戏早期和跨版本功能用官方实录核实，少量晚章节与专属支线都可换题。",
    ],
    modes=[dict(id='default', label="三国真龙传 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
