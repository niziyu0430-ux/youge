"""Cute War：Zero 萌系战争：零 Steam Windows 本体问卷."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'CWZR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("store", "Steam 简中商品说明 · 关卡和视角",
           "https://store.steampowered.com/app/780930/Cute_WarZero/?l=schinese",
           "九关，三阵营，单人，镜头可平移、旋转与缩放；双三层地图拉近可隐藏建筑。",
           "简中商品名称与界面语言区分，只谈 2018 Windows。"),
    source("english", "Steam 英文商品 · 阵营",
           "https://store.steampowered.com/app/780930/",
           "骑士、维京和武士/ samurai、六类单位、低多边形、九关和英语界面，单人对电脑。",
           "不推定 UI 的具体中文用字，阵营名用含义对应的简中写法。"),
    source("intro", "官方视频 · 标题、草坡木桥与雪地船",
           "https://store.steampowered.com/app/780930/Cute_WarZero/?l=schinese",
           "0 秒石城背景；3–12 秒草地木桥与六角格；15–30 秒白色海岸、木船和红绿角色条。",
           "视频的标题界面有中文，但正式商店语言仅列出英语。"),
    source("video", "官方视频 · 木层、碎石、雪屋、竹林和石城",
           "https://video.akamai.steamstatic.com/store_trailers/780930/144474/17948f982b411dcbc63051a44e95545b5c959030/1751145027/hls_264_master.m3u8?t=1518161358",
           "33–54 秒木层与可见建筑变化；57–72 秒碎石和草坡；75–90 秒雪屋；93–105 秒夜色竹林；108–129 秒石城楼梯与透明层；132–156 秒十字石路；159–168 秒红毯火盆。",
           "只用已看见的镜头和场景，不复原敌我行为。"),
    source("snow", "官方截图 · 雪地海岸",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/780930/ss_24783e2a4c691d81debd3b496dc577ae98630fe4.1920x1080.jpg?t=1519302733",
           "雪地、冰边平面、人影和船的木板。",
           "不用敌我配置。"),
    source("rocks", "官方截图 · 碎石草坡",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/780930/ss_44f24425553c28bdecc5aa2d704a4265ea7c9830.1920x1080.jpg?t=1519302733",
           "块状岩石、植物、绿色六角格与角色头顶条。",
           "仅问画面信息。"),
    source("wood", "官方截图 · 水上多层木架",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/780930/ss_c37447e1ff641f191367b33e733a327324b0ab77.1920x1080.jpg?t=1519302733",
           "木梁、地板、围栏，以及透视后看到的下层。",
           "只讨论游戏镜头。"),
    source("statue", "官方截图 · 石城雕像",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/780930/ss_5e22764c304994723d1c7da8c7a9c2109e04a705.1920x1080.jpg?t=1519302733",
           "石像、墙壁、楼层、局部暖光和暗蓝阴影。",
           "不推定具体阵营和场景任务。"),
    source("fire", "官方截图 · 红毯火盆",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/780930/ss_f0d372171c2386f1312c2405aa838d8f8fa4fb72.1920x1080.jpg?t=1519302733",
           "红色长毯、重复火盆、巨型石柱、人物条。",
           "仅用美术和反馈。"),
]


GROUPS = [
    ("三阵营先用哪个", "初识角色与回玩角度，不询问作战部署。", [
        ("骑士或维京", "能用骑士和维京人时，你先选谁？",
         [("先用骑士，看那套角色造型", "a"), ("先试维京人，熟悉另一套面孔", "r")], "english"),
        ("最初三个阵营", "第一次点阵营，你先看什么？",
         [("先挑我最有代入感的一边", "r"), ("每边都先看一眼造型", "a")], "english intro"),
        ("想换成武士", "玩过一边后，下一关你会？",
         [("换武士看人物是否好认", "i"), ("继续用已经认熟的阵营", "t")], "english"),
    ]),
    ("关卡的第一眼", "能在游戏画面切换视点，选择整体或局部。", [
        ("草坡有木桥", "草坡上看到木桥，你会怎么摆视角？",
         [("拉远看桥和草地怎么连", "navigation_information_review"), ("拉近看桥板和边上的草", "a")], "store intro"),
        ("雪岸边的船", "一看到雪地旁的木船，你先干什么？",
         [("把镜头移到船边看清形状", "w"), ("先在原处辨认角色头顶的条", "f")], "store snow intro"),
        ("竹林那一侧", "晚上那张图区有白竹叶，你会？",
         [("把镜头拉到能看到整片竹林", "a"), ("留在现有角度，先玩这一轮", "pace_flexible")], "store video"),
    ]),
    ("建筑遮住下面", "充分利用多层、旋转与隐藏功能，不涉真实场景。", [
        ("木架挡了一角", "水上木板挡住下层，你先试？",
         [("拉近，让挡路的建筑淡掉", "f"), ("转个方向再看", "p")], "store wood video"),
        ("石城楼梯口", "石城楼梯看不清上下接法，你会？",
         [("切角度找楼上楼下的连线", "p"), ("拉远看城墙整体怎样布置", "navigation_information_review")], "store statue video"),
        ("雪屋黑屋顶", "积雪木屋的顶挡住视线，你先？",
         [("试着拉近看下层细节", "w"), ("把镜头往旁边挪开", "pace_flexible")], "store video"),
    ]),
    ("改变画面大小", "平移、远近和旋转带来的可读性偏好。", [
        ("六角格贴得紧", "六角格一多看不过来，你会？",
         [("缩到能看完整片格子的距离", "navigation_information_review"), ("把镜头移到眼下在看的一个角色", "r")], "store rocks intro"),
        ("红绿条挨得很近", "雪地上红绿两种条叠着时，你怎么办？",
         [("换个角度，让它们比较好认", "f"), ("拉近看角色模型，凭造型辨认", "a")], "store snow intro"),
        ("火盆后看不全", "火盆边石柱挡住一部分，你先？",
         [("把画面绕过去看完整", "p"), ("先看这一侧认得出的部分", "pace_flexible")], "store fire video"),
    ]),
    ("看看古城的细节", "以确切物件为题体，引出个人观察方向。", [
        ("石像雕在哪面", "路过暖光照着的雕像，你先看？",
         [("转过去看雕像另一面", "a"), ("拉远看看这层还有哪些房", "w")], "store statue"),
        ("石墙边的脚下", "浅色城墙和向下的阶梯一起入画，你先？",
         [("沿阶梯转视角看另一层", "w"), ("拉远确认这一层都有些什么", "navigation_information_review")], "store video"),
        ("红毯火盆", "一排火盆围着红毯，你先注意哪处？",
         [("先认红毯穿过这层地图的样子", "w"), ("看火盆光照到墙的颜色", "a")], "fire video"),
    ]),
    ("游戏中还有哪些景", "不同站点可辨认说明作为继续游戏动机。", [
        ("十字石路", "到石砖十字路，你先调整哪儿？",
         [("拉远看这几条路怎么接", "p"), ("移近看看石砖和附近的绿叶", "a")], "store video"),
        ("块状岩石边", "进到碎石遍地那关，你更想？",
         [("多扫过一圈，看草地边还有什么", "w"), ("留在最清楚的角度继续", "t")], "store rocks"),
        ("木板下有水", "木板关第一次多看到一层，你会？",
         [("沿水边看看还有几个平台", "w"), ("先看六角格有多大范围", "navigation_information_review")], "store wood video"),
    ]),
    ("面板和反馈", "只比较看得到的游戏高亮、数值条与风格。", [
        ("红六角出现在雪地", "雪地上红色六角区出来，你先看？",
         [("认清亮了几块格", "navigation_information_review"), ("看颜色在雪背景里有多显眼", "a")], "snow intro"),
        ("绿色格出现了", "绿色格子在石头间一亮，你会？",
         [("确认边缘在哪几块石头旁", "f"), ("接着按已用熟的角度玩", "t")], "store rocks"),
        ("角色上方两色条", "有几个人物挤在一起，你先看？",
         [("先看头顶的条便不便于分开", "f"), ("看不同角色的衣服轮廓", "a")], "rocks snow english"),
    ]),
    ("一关之后", "已有九关和不同阵营，以回玩和继续对照。", [
        ("三层第一次结束", "玩过一回三层地图，接下来你想？",
         [("回到同一类关，把镜头弄顺", "t"), ("接着看没体验过的地图", "w")], "store video"),
        ("一关没玩顺", "一关没有玩顺，你下次会？",
         [("换个镜头方式再走一遍", "i"), ("保留熟悉角度，多看几次", "t")], "store english"),
        ("九关只过了一些", "还有没玩的关，你下次想做什么？",
         [("继续把地图一个个玩过去", "q"), ("换另一个阵营玩一关", "r")], "english store"),
    ]),
    ("关卡画面回忆", "从可辨认的室外和船上地貌回想趣味。", [
        ("木架一层一层", "想起木架和水面，你先想到？",
         [("上下的板子会在镜头里交叠", "p"), ("水和木头配在一起很好看", "a")], "wood video"),
        ("木屋外的雪", "雪屋那张图什么记得最牢？",
         [("白雪上围着黑房", "a"), ("镜头移过去，下层才看全", "f")], "store video"),
        ("短草铺开", "想起碎石草地，哪个印象比较深？",
         [("这种地形用几块多边形就能看懂", "a"), ("很多块地形拼起来要看角度才认清", "p")], "rocks video"),
    ]),
    ("人物造型回忆", "区分阵营、人物、即时显示的吸引点。", [
        ("三种人站一起", "骑士、维京人和武士，什么让你记住他们？",
         [("阵营名字一听就是三种不同气质", "r"), ("衣服和轮廓差异一眼可认", "a")], "english intro"),
        ("术语只有英语", "玩这版时，你怎么记住不同人物？",
         [("认面孔、衣服和形状", "a"), ("看画面里文字和图标怎么配", "navigation_information_review")], "english snow"),
        ("六种单位的样子", "玩了一些关后，什么让你愿意认单位？",
         [("想分清楚游戏里见到的各种单位", "c"), ("想看喜欢的阵营做得像什么", "r")], "english intro"),
    ]),
    ("镜头手感回想", "用确证的多层显示和颜色回想。", [
        ("房顶会淡掉", "拉近后建筑隐藏，喜欢哪点？",
         [("上下层终于能看出关系", "p"), ("视野一下变清楚了", "f")], "store wood video"),
        ("城墙出现尺寸差", "缩近石城时什么最有意思？",
         [("我能注意到之前漏看的雕像", "w"), ("拉远再看才知道房间有多大", "a")], "store statue"),
        ("石路的大小", "看大视角下那条十字石路，你记得？",
         [("绿林把路包在中间的画面", "a"), ("镜头调整时很容易找到同一路口", "f")], "video store"),
    ]),
    ("下次重新打开", "从进度、造型和阅读方式理解回玩。", [
        ("想看不同阵营", "再打开这作，多半会想？",
         [("玩以前没选过的阵营", "r"), ("同一关试一种新的镜头看法", "i")], "english store"),
        ("还想去石头城", "回想红毯和火盆，你喜欢哪点？",
         [("光影给多边形地方添了颜色", "a"), ("多层关卡里总有块想再看一遍", "w")], "fire store"),
        ("下一张地图还空着", "想把剩的关卡玩下去，最期待？",
         [("把九关都亲手走完", "q"), ("看看草坡、雪屋之后还有什么", "w")], "store intro video"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'CWZRS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'CWZR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="只解读本作的幻想阵营视觉、关卡造型、镜头阅读和游戏内图形取向。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="cutewarzerosteam", title="Cute War：Zero 萌系战争：零", game_ids=["steam-780930"],
    scope="F chord 繁弦在 Steam 发行的 2018 年 Windows 单人本体《Cute War：Zero 萌系战争：零》，用官方关卡画面和已确认镜头功能。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "官方商品名自带简中名，但 Steam 可用语言只列英语。官方演示里的中式字符不证明正式版支持简中。",
        "九关采用实机可辨认的地点与视觉元素，不虚构关卡名字、联机、解锁、关底奖励或真实战棋战术。",
    ],
    modes=[dict(id='default', label="Cute War：Zero 萌系战争：零 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
