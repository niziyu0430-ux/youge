"""冬日树下的回忆AFTER Steam Windows 独立续篇题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'WINTERAFTER_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "午后零时、MagicaLuv 官方 Steam 续篇",
           "https://store.steampowered.com/app/2546970/AFTER/?l=schinese",
           "Windows 单独产品，2023-12-19 公开，点击阅读，动态 CG，承接真结局；主题曲原唱 yoe awa。",
           "只用已经发布版本内容，旁白与文本为核心，无配音依赖。"),
    source("ORIGINAL", "系列官方网站的原篇与AFTER对应项",
           "https://www.xwuxwu.com/fuyuki/",
           "官网在关于部分分别列原作和AFTER两个产品、制作与动态图。",
           "系列公告包括前作和计划重制，不用来确认本续篇已实装系统。"),
    source("PLAY", "井三姨 Windows 原版游玩叙述与原画截图",
           "https://www.taptap.cn/moment/720696981176977046",
           "标明 Steam 日后谈；具体记录温泉改期、小亦重新成为小忆和言叶、出差后练做饭与换衣服、电玩城、温泉、万圣节和流星雨。",
           "仅核读到的剧情；有关发行日期以 Steam 商品页为准。", "firsthand"),
    source("KITCHEN", "官方实机：两种颜色围裙的厨房",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2546970/ss_9504532952153cb9cefe1a7c96c5e8615abbe3de.1920x1080.jpg?t=1768140273",
           "同屏蓝围裙、粉围裙、料理练习和底栏 Q.Save、Q.Load、Save、Load、Auto、Screen、Menu、Config 和 Title。",
           "公开 Steam Windows 续篇实机图，底部阅读控件据图核对。"),
    source("GIFT", "官方实机：最喜欢的小白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2546970/ss_6963fed4003130dd7ebb86d276ed844a61231d56.1920x1080.jpg?t=1768140273",
           "有玻璃、两人黑色服装，小白是言叶曾从 sensei 收到的礼物。",
           "公开 Steam Windows 续篇实机图，底部阅读控件据图核对。"),
    source("SCHOOL", "官方实机：小忆在教学楼外",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2546970/ss_d2d1815a9be7feefa792f678d5eb96a20f56427c.1920x1080.jpg?t=1768140273",
           "镜头为绿树与道路，小忆在墙边探出身说想去教学楼。",
           "公开 Steam Windows 续篇实机图，底部阅读控件据图核对。"),
    source("WAKE", "官方实机：醒来后的卧室对白",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2546970/ss_7227fe014e662ca9d025276d4cbf74e65e01151c.1920x1080.jpg?t=1768140273",
           "言叶和小忆同屏，言叶的台词与闭眼笑脸同时可见。",
           "公开 Steam Windows 续篇实机图，底部阅读控件据图核对。"),
    source("CLOTHES", "官方实机：两套没见过的新衣",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2546970/ss_173522e8502070c5d5d54856b412276491f26435.1920x1080.jpg?t=1768140273",
           "sensei 的对白留意两套服装，立绘分别用黑结、蓝结等细节。",
           "公开 Steam Windows 续篇实机图，底部阅读控件据图核对。"),
    source("GROVE", "官方实机：绿树前伸手的言叶",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2546970/ss_c494cdd15522ea7e0949f1c1a2e0e5544dcf0dce.1920x1080.jpg?t=1768140273",
           "蓝天树影之下言叶伸手、小忆在旁，底栏可用于阅读和存读。",
           "公开 Steam Windows 续篇实机图，底部阅读控件据图核对。"),
    source("SD", "官方实机：生气的言叶Q版",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2546970/ss_dde7e26e3b726ecee88a66e65abcb3c6d8c7e08b.1920x1080.jpg?t=1768140273",
           "言叶举起双手、Q版表情与黄闪线同时呈现。",
           "公开 Steam Windows 续篇实机图，底部阅读控件据图核对。"),
    source("NIGHT", "官方实机：小忆夜里翻身",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2546970/ss_17030d8dab3a150d371a97df70bebaa7f5696b6a.1920x1080.jpg?t=1768140273",
           "蓝调卧室动态 CG，描写小忆睡着后的动作。",
           "公开 Steam Windows 续篇实机图，底部阅读控件据图核对。"),
    source("CREDITS", "官方实机：制作名单",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2546970/ss_6c3f46c11628f60c4ca9898f2e347e01db179ba7.1920x1080.jpg?t=1768140273",
           "结尾出现制作名单并倒计时返回主界面。",
           "公开 Steam Windows 续篇实机图，底部阅读控件据图核对。"),
]


GROUPS = [
    ("顺着谁的讲述", "比较前进速度、看人物与了解续篇日常。", [
        ("醒来同屏", "一睁眼看见言叶和小忆都在，你怎么读这几句？",
         [("留意两人的神情再点下一句", "r"), ("连着读完，看接下来怎么解释", "s")], "WAKE PLAY"),
        ("温泉改期", "开场温泉之旅改期，准备回家时你怎么读？",
         [("慢几句，看看小亦和 sensei 当时的反应", "r"), ("继续翻，想早点知道回家之后怎样", "s")], "PLAY STORE"),
        ("出差回来", "sensei 出差回家，听说她们学了新事，你先留意哪件？",
         [("练起了厨艺，有自己的日常了", "r"), ("她们还去了电玩城，想接着看那段", "w")], "PLAY KITCHEN"),
    ]),
    ("点下一句还是留一会儿", "比较看动作、听主题气氛与迅速接着读。", [
        ("围裙练厨艺", "料理练习切到两套围裙时，你会怎么读？",
         [("停几秒看清厨房和围裙", "a"), ("点下一句，看看谁更忙", "r")], "KITCHEN PLAY"),
        ("小忆探头", "教学楼外小忆从墙边探出来，你先注意什么？",
         [("她悄悄说想去哪", "r"), ("框外的树和小忆的构图", "a")], "SCHOOL"),
        ("等翻身画面", "夜里小忆翻身，下一句可以点了，你会？",
         [("停一停，看动态画面有没有变化", "a"), ("接着读文字，想知道她在想什么", "s")], "NIGHT STORE"),
    ]),
    ("手动还是自动", "比较自己停顿、连续阅读和照顾叙事内容。", [
        ("卧室两人讲话", "卧室里两个人一起说话，你会怎样继续？",
         [("自己一下一下点，好停在想看的表情", "r"), ("开自动，让几句对白连着过去", "pace_flexible")], "WAKE"),
        ("温泉到站", "两人换了新衣准备出行，这段怎么读？",
         [("手动点，换场时留几秒看衣服", "a"), ("开自动，顺着温泉旅行往下看", "s")], "CLOTHES PLAY"),
        ("流星雨夜", "读到流星雨那晚，你更想用哪种读法？",
         [("关自动，看到喜欢的画面就停一停", "a"), ("让自动继续，跟着走完这一整段", "s")], "PLAY GROVE STORE"),
    ]),
    ("想留在哪一帧", "比较记录、快速保存和连续推进的玩家习惯。", [
        ("做饭存一个", "小忆和言叶一起学做饭，你想怎么留住这一幕？",
         [("开保存，留一格给这段厨房日常", "game_recording"), ("先接着读，等这一段收尾再存", "pace_flexible")], "KITCHEN"),
        ("路上快存", "绿树前言叶朝你伸手，你现在会点什么？",
         [("快速保存，日后重看", "game_recording"), ("继续读，当场把这段看完", "s")], "GROVE"),
        ("读回换装前", "刚读过两套新衣的那几句，想回头怎么办？",
         [("从对应存档再看整段换装", "game_recording"), ("先留在当前节奏，顺着读下去", "pace_flexible")], "CLOTHES STORE"),
    ]),
    ("对白和画面", "比较读文字、看插画与辨认角色关系。", [
        ("放大注意力", "小白的对白出来后，你会在这页停在哪儿？",
         [("多看礼物和玻璃那边的画面", "a"), ("再读一句，想知道言叶为什么惦记它", "r")], "GIFT"),
        ("Q版发火", "言叶突然变成Q版举手，你会怎么做？",
         [("停下来，把夸张表情看个够", "a"), ("翻下一句，看其他人怎么接", "r")], "SD"),
        ("新衣镜头", "sensei 说起两套没见过的衣服，你先注意哪一边？",
         [("看服装和发饰用了什么颜色", "a"), ("看两人怎么回应他的夸奖", "r")], "CLOTHES"),
    ]),
    ("今晚从哪续", "区分合适的续读节奏、存档回看与认真读过场。", [
        ("晚上还剩一页", "小忆正睡着，今天也快读到时间了，你怎么做？",
         [("停在这幕存一下，下次连着读", "game_recording"), ("手动多翻几句，等场景换了再停", "pace_flexible")], "NIGHT"),
        ("开场回家保存", "下次想回看小亦返家和醒来那段，你会怎样留？",
         [("把档存到返家前，连原因一起重看", "game_recording"), ("等小忆和言叶同屏再存，直接看她们", "r")], "PLAY WAKE"),
        ("绿树场景结束", "读到言叶朝你伸手这一句，你什么时候接下一句？",
         [("把文字看完就接，不断读到下一幕", "s"), ("停在这页多看一会儿再接", "a")], "GROVE"),
    ]),
    ("人物声音怎么读", "观察点按、角色表情与条件清楚的注意取舍。", [
        ("卧室看字幕", "两个人的立绘很像，读到对白时你先确认什么？",
         [("看名字栏，确认这句是谁在说", "navigation_information_review"), ("看两个人的表情，再接一句", "r")], "WAKE"),
        ("校门一句话", "小忆提起教学楼时，你怎么跟上这段？",
         [("先读她打算去哪儿", "r"), ("看清她在哪探出头，再读下一行", "a")], "SCHOOL"),
        ("谁叫sensei", "流星雨那晚读到一声「sensei」，你先留意什么？",
         [("从叙述里看是谁在喊他", "r"), ("先停在回头那一幕看看画面", "a")], "PLAY STORE"),
    ]),
    ("回到起点", "比较再读、制作留意和换读法。", [
        ("重开还是读档", "退出再回来想看厨房那段，有留档你会怎么选？",
         [("载入厨房附近的档，读这段就够", "game_recording"), ("从开头再读，想看看他们怎么过到这里", "s")], "KITCHEN STORE"),
        ("片尾名单", "片尾名单出现，主界面就要回来，你会？",
         [("等一会儿，看看是谁做的画和演出", "a"), ("返回主界面，想接着回看存下的一幕", "game_recording")], "CREDITS STORE"),
        ("白天再读", "想在白天重看睡前那几页，你更愿意怎么读？",
         [("调回手动，想慢慢看蓝色的房间", "a"), ("点自动，连着听配乐和读字幕", "pace_flexible")], "NIGHT STORE"),
    ]),
    ("先记住哪个人", "比较人物、故事连接与视觉差别。", [
        ("小亦开头", "开头小亦提出去温泉，你更记得什么？",
         [("她突然想再去一个地方的那股劲", "r"), ("这一趟改期怎么把几个人带回家", "s")], "PLAY"),
        ("两人又碰面", "回想醒来看见小忆和言叶，最记得什么？",
         [("两人又能面对面说话", "r"), ("小亦的经历没有一同回来的意外", "s")], "PLAY WAKE"),
        ("言叶的小白", "回想言叶最喜欢的小白，你最忘不了什么？",
         [("她记得是谁送她这个礼物", "r"), ("故事专门把一个小礼物的画面留给了她", "a")], "GIFT"),
    ]),
    ("日常的样子", "区分对生活、关系和画面动感的回忆。", [
        ("那场料理", "回想料理练习，哪一眼更让你觉得日子变了？",
         [("两个人都知道要帮忙做点什么", "r"), ("蓝粉围裙一换，整间厨房都有了颜色", "a")], "KITCHEN PLAY"),
        ("角色换新衣", "两套新衣一起亮相时，你最先记住了什么？",
         [("一黑一蓝的配色区别", "a"), ("她们开始会自己挑想穿的衣服", "r")], "CLOTHES PLAY"),
        ("晚上的房间", "那段夜里小忆翻身，你还记得哪一点？",
         [("只是一点小动作，却像家里的平常一晚", "h"), ("看着光和头发轻微变化的画面", "a")], "NIGHT"),
    ]),
    ("哪幅图让你停", "观察动态表情、景物和文字组合带来的回味。", [
        ("绿树那次伸手", "绿树下言叶伸手的画面，什么更容易回想起来？",
         [("言叶笑着把手伸过来", "r"), ("身后树影和蓝天的颜色", "a")], "GROVE"),
        ("学校玻璃旁", "想起教学楼外那一幕，你更记得什么？",
         [("小忆弯过墙角露出一点的样子", "r"), ("画框叠在晴天绿树上的样子", "a")], "SCHOOL"),
        ("Q版一瞬间", "想起言叶Q版举手时，哪点更有意思？",
         [("大大的脸和夸张的手势", "a"), ("她在这群人面前说话很放松", "r")], "SD"),
    ]),
    ("重温日后谈", "比较回味人物、场景或阅读安排的理由。", [
        ("想到后日谈", "回想通关后还想打开续篇时，你更想找回什么？",
         [("那些说起以前又过着新日子的对白", "s"), ("一张最喜欢的动态插画", "a")], "STORE PLAY"),
        ("旅行段落", "温泉那段读完，你若重看，会留意哪一面？",
         [("小忆和言叶说给 sensei 的心里话", "r"), ("换上新衣再出门的那点郑重", "a")], "PLAY CLOTHES"),
        ("流星雨后的空闲", "流星雨那晚走完，你最想做什么？",
         [("载入那一段，最后再看一眼", "game_recording"), ("让故事停在这里，保留读完的感觉", "pace_flexible")], "PLAY STORE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'WINTERAFTERS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'WINTERAFTER_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="这里记录你读这段日后谈时更喜欢留意的人物、画面和阅读节奏。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="wintertreeaftersteam", title="冬日树下的回忆AFTER", game_ids=["steam-2546970"],
    scope="Steam Windows 2023年12月19日公开的免费独立续篇。以原先已经公开、可点击阅读的动态 CG 和剧情为准。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "原作《冬日树下的回忆》为 steam-2403320，续篇为 steam-2546970。人物承接原作真结局，题里所问均是续篇实际场景。",
        "续篇主要为线性点击阅读，行动题写玩家在读具体场面时的可用按钮或阅读动作，不把故事叙述当作分线选项。",
        "2.0 重制宣发、全语音、新角色和前作的结局达成条件未入题。",
    ],
    modes=[dict(id='default', label="冬日树下的回忆AFTER · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
