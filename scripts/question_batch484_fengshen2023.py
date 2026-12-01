"""封神榜2023 Steam Windows 原生本体专属题包."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'FENGSHEN23_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STORE", "FC Maker Steam 原生本体发行与章节",
           "https://store.steampowered.com/app/2581570/2023/?l=schinese",
           "Windows 单人正式版。哪吒、小龙女、杨戬、姜太公，八主线加十四支线。龙宫、太乙、十殿、九龙岛、西岐、火云洞、朝歌。道具、属性与回合后统计。",
           "早期与后期仅从具体章节使用；不含手机端按键、礼包或概率。"),
    source("CHAPTER", "FC Maker 自刊章节列表与人物",
           "https://www.taptap.cn/moment/467093522063820395?group_id=670952",
           "厂商按封神榜2023列出南海蟹将军、黑白无常、渭河龙王、邓婵玉、飞云洞土行孙、奔雷洞雷震子、九曲黄河阵等；与Steam章节正文交叉确认。",
           "只交叉核对与 Steam 同名、同样的内容，无移动版设置。"),
    source("TREES", "Steam 实机：初始地貌",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_64736dcea9059d0a648862babb2bb7ba7469b55d.1920x1080.jpg?t=1695996012",
           "蓝海围着小块陆地，粉树、大树和草地；单人小像素身影。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("SEA", "Steam 实机：海底殿宇",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_5fe205ffcffc12c6304058643e91eb6a5d40b478.1920x1080.jpg?t=1695996012",
           "蓝色海底光柱、砖路、有围栏的海底建筑入口。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("LONGNU", "Steam 实机：小龙女开口",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_ffb30a279d96efa492d3ee64851b3d8f7eb32744.1920x1080.jpg?t=1695996012",
           "洞内带小龙女立绘的对白框，穿粉红色的角色。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("HELL", "Steam 实机：平等王与地府台阶",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_09ce36555ecfa5df681267d10cd293a2a6db206e.1920x1080.jpg?t=1695996012",
           "平等王画像、地府石阶与若干洞室、宝箱、蓝灯。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("BRIDGE", "Steam 实机：桥、绿地与粉色树林",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_599d5722fbf9fb1d4a78cb12ec6b84727e87e743.1920x1080.jpg?t=1695996012",
           "世界图里可见跨海的窄桥、岸边粉树林、山脊与地图岔路。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("DENG", "Steam 实机：邓婵玉与五光石",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_b91df420aa517827fa8d2ae91610dc8796751124.1920x1080.jpg?t=1695996012",
           "邓婵玉出现于有瀑布的洞室，给出带名称的宝物五光石。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("SHRINE", "Steam 实机：洞室牌位和宝箱",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_35bb4bfc96db30cdfa60af3e98ab777099a08eef.1920x1080.jpg?t=1695996012",
           "迷宫出口样洞口、左边石牌和右侧宝箱同一屋。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("ISLE", "Steam 实机：小岛与小船",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_36f6fe6a7ca4ed0435e6309585cfcb53676c3341.1920x1080.jpg?t=1695996012",
           "小船停在孤岛外的栈桥，岛上正中有一所小屋。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("FIRE", "Steam 实机：火云洞",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_c22f5a3de8c98f2d2f3886cb167481642bd72962.1920x1080.jpg?t=1695996012",
           "题签明确写火云洞，有三位仙人样角色和橙色岩浆背景。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("FIGURES", "Steam 实机：神字号殿与石柱",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_a824e08ad253b011b357febddaf36ddedc048494.1920x1080.jpg?t=1695996012",
           "室内有六根立柱、后墙的神字、左右蓝色晶状造型。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("SNOW", "Steam 实机：冰洞",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_98ca257efdd48dc8dd778cea2cfede4083567836.1920x1080.jpg?t=1695996012",
           "冰蓝地形多条岔路、箱子与两根金柱中间的洞口。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("CLOUD", "Steam 实机：云霄在坡顶",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_9c695ffe01f66f05f105f4c30009ba85a688ce9a.1920x1080.jpg?t=1695996012",
           "草地上云霄等人和本方角色；下方阶梯，左下有对白框。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("GOURD", "Steam 实机：水下找到血葫芦",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_d3131c1011e53ef3a74768c047c54bc629354b7f.1920x1080.jpg?t=1695996012",
           "深蓝竖层和气泡特效，对话框明确显示血葫芦。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("MANY", "Steam 实机：阵法的石座",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_8bb4118aa58f4f0c2787f475ec5d7cafa14572a6.1920x1080.jpg?t=1695996012",
           "成排黑石座、绿亮点和队伍；游戏系统提示框叠于场地。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
    source("WHEELS", "Steam 实机：获得风火轮",
           "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2581570/ss_b2731fc13d7bfd2d8c6dc8c826b6350efbfb514a.1920x1080.jpg?t=1695996012",
           "洞底多处宝箱，弹字显示获得风火轮。",
           "图来自 App 2581570 Windows 发行方的实机素材，采用所见地点与道具名。"),
]


GROUPS = [
    ("刚出发走哪边", "比较接主线、在可走的角落自行探索。", [
        ("蓝海边起步", "哪吒走到海边，你会先往哪看？",
         [("看海边能下到龙宫的地方", "q"), ("先沿岸走走，看有没有漏掉小路", "w")], "STORE TREES SEA"),
        ("地面桥头", "过海边那座窄桥后，你先沿哪里走？",
         [("往粉色树林那侧看看", "w"), ("沿最大的路往下一站走", "q")], "BRIDGE"),
        ("小船靠岛", "小船到了一座只有小屋的岛，你怎么安排？",
         [("上小岛看看屋边有什么", "w"), ("先把原来的赶路走完", "q")], "ISLE"),
    ]),
    ("道具到手之后", "区分知道作用、收藏与投注在角色成长。", [
        ("山洞右边木箱", "进到一间有石牌和宝箱的洞室，你先查哪边？",
         [("掀右边的宝箱", "c"), ("先看左边的石牌有什么", "p")], "SHRINE"),
        ("扫到风火轮", "拿到风火轮，接着想干什么？",
         [("看看刚到手的道具头一眼长什么样", "c"), ("继续去看看洞里还剩哪些箱子", "w")], "WHEELS STORE"),
        ("邓婵玉的五光石", "邓婵玉把五光石交给你，你先做什么？",
         [("翻背包查它的说明", "management_status_review"), ("收下继续读她接着说什么", "r")], "DENG STORE"),
    ]),
    ("洞里岔口", "比较现场看图、找箱子与向已知场景走。", [
        ("海底殿宇", "海底找到被围栏围住的殿，你先怎么走？",
         [("从入口进去，看看有谁", "r"), ("先沿外边看一下没到过的角落", "w")], "SEA"),
        ("平等王隔间", "地府石阶旁有箱子也有新房间，你先去哪？",
         [("先绕过去看看箱子里有什么", "c"), ("先看新房间是哪位殿王", "s")], "HELL STORE"),
        ("冰洞双目标", "冰洞里一边是下一个洞口，一边还有箱子，你先去？",
         [("先收冰路上露出来的箱子", "c"), ("从洞口往下一个房间走", "q")], "SNOW"),
    ]),
    ("角色刚开口", "比较愿意慢读对白、看立绘与先走路。", [
        ("小龙女洞里", "第一次见小龙女站在洞里，你更愿意怎么读？",
         [("慢一点，留意她怎么看哪吒", "r"), ("接着往下点，先看这一家子怎么收场", "s")], "LONGNU STORE"),
        ("云霄的招呼", "坡顶云霄出来说话，你会怎么停留？",
         [("读她的话，看看接下来要去哪儿", "s"), ("停一停看她那身颜色与身后的人", "a")], "CLOUD"),
        ("太乙给指点", "太乙真人让哪吒去地府修行，你接下来怎么做？",
         [("顺着指点，沿主线去找入口", "q"), ("先理一下从前发生的事，再动身", "s")], "STORE"),
    ]),
    ("压一压进度", "观察支线、主线与人物招募兴趣。", [
        ("南海另一件事", "哪吒闹海时还有南海蟹将军的支线，你先顾什么？",
         [("先去看看蟹将军那边的故事", "w"), ("先跟四海龙王的主线走", "s")], "STORE CHAPTER"),
        ("地府另外的名字", "地府碰到黑白无常的支线，你这次怎么选？",
         [("去看黑白无常和主线有什么勾连", "w"), ("先去见仍没遇到的那位殿王", "q")], "CHAPTER STORE HELL"),
        ("飞云洞土行孙", "路上碰到飞云洞的土行孙支线，你怎么选？",
         [("先做土行孙那段故事", "r"), ("把手头的主线一段读完再回来", "q")], "CHAPTER STORE"),
    ]),
    ("面板该先看啥", "比较队伍成长、道具使用和继续探索。", [
        ("属性道具", "发现一件能提基础属性的道具，你先做什么？",
         [("翻哪吒的属性，想好给谁", "g"), ("留在背包，先查这地儿还有什么", "c")], "STORE"),
        ("队伍有新伙伴", "小龙女入队后，你先去哪里看？",
         [("翻人物技能，认一认她的特点", "b"), ("继续往九龙岛走，看看她怎么说话", "s")], "STORE LONGNU"),
        ("一场结束", "哪吒一行打完一场，统计出来了，你先做什么？",
         [("查得到的道具和收获", "management_status_review"), ("先收起统计，看看地图下一站", "q")], "STORE"),
    ]),
    ("给一段故事加时间", "比较顺故事走与多留几个画面的取舍。", [
        ("火云洞三仙", "刚站到火云洞的仙人面前，你会？",
         [("直接上前读和仙人的对话", "s"), ("留几秒看四周熔岩，再去说话", "a")], "STORE FIRE"),
        ("神字号厅", "到有蓝水晶和金柱的神字号厅，你先走哪里？",
         [("沿中间的柱子走过去", "q"), ("先看看左右两块蓝水晶", "a")], "FIGURES"),
        ("早期海底光柱", "刚下到蓝光的海底，你会先干什么？",
         [("先走到海底建筑边找门", "w"), ("停一下看看蓝光和气泡怎么画", "a")], "SEA"),
    ]),
    ("终章或前路", "比较赶剧情、先梳理线索和记录。", [
        ("大漩涡收宝", "大漩涡找到血葫芦后，你会去哪？",
         [("回去接着走朝歌的故事", "s"), ("再往旁边看看还有没有没开的箱子", "c")], "GOURD STORE"),
        ("穿过阵图", "在有成排石座的地方看到系统提示，你会？",
         [("先把提示读完，再试着走", "navigation_information_review"), ("先看看整个图怎么布的，再找就近的路", "w")], "MANY"),
        ("地图换色", "从粉树林走到下一块地面，你喜欢怎么记这条路？",
         [("记住来时的桥和粉树位置", "navigation_information_review"), ("边走边认，不把路线提前定下来", "w")], "BRIDGE TREES"),
    ]),
    ("跟着谁走得更远", "区分角色变化、道具发现和故事演进。", [
        ("小龙女第一印象", "想起最初见到小龙女，更记得哪一点？",
         [("她站出来接哪吒的话", "r"), ("地底洞里出现彩色立绘的反差", "a")], "LONGNU"),
        ("他的伙伴多了", "哪吒、小龙女和杨戬一起走到九龙岛时，你最有感的是？",
         [("他们总算能做成一支队伍了", "r"), ("同一条路能带着不同角色本事往前走了", "b")], "STORE"),
        ("火云归来", "回想西岐去火云洞的事，更记得谁的部分？",
         [("杨戬梦里听了师父指点", "r"), ("到火云洞以后仙人怎么开口", "s")], "STORE FIRE"),
    ]),
    ("记住一件东西", "比较宝物作用、造型和触发剧情。", [
        ("海下葫芦", "回想找到血葫芦，哪一点你印象更深？",
         [("它把水底这段接到了朝歌", "s"), ("深蓝水底弹出道具名字的那一下", "a")], "GOURD STORE"),
        ("风火轮进包", "风火轮到手那一刻，你喜欢哪个感觉？",
         [("找到认得出的封神宝物", "c"), ("发现之前绕进箱子房没白走", "w")], "WHEELS STORE"),
        ("在邓婵玉面前", "想起邓婵玉给五光石，你更记得什么？",
         [("她把东西留下时说话的样子", "r"), ("小洞室里颜色很亮的那块宝物", "a")], "DENG"),
    ]),
    ("哪个地方值得留一眼", "观察熟悉景色、人物图像和空间特征。", [
        ("初见彩树", "早期陆上走了几段，你脑海里最容易出现哪一块？",
         [("蓝海围着小片粉色林子", "a"), ("地图上终于走出只有哪吒的地方", "w")], "TREES BRIDGE STORE"),
        ("地府里面", "玩过地狱历险后，回想更鲜明的是？",
         [("平等王的头像和名字", "r"), ("并排房间和一层层石台阶", "a")], "HELL"),
        ("洞里见冰", "看过冰洞后，哪一处最值得重走一下？",
         [("一整块浅蓝冰面，跟外围反差大", "a"), ("岔路能通到旁边的箱子", "c")], "SNOW"),
    ]),
    ("回去为了哪段", "比较补支线、角色、补收集与重看画面。", [
        ("龙宫回头看", "后来还想回到哪吒闹海，理由更像哪个？",
         [("想多看一段龙宫的人物对白", "r"), ("想看看原来漏了哪条海底路", "w")], "STORE SEA"),
        ("西岐回想", "想重读《救援西岐》，会选哪段先看？",
         [("杨戬说起梦里的指点", "r"), ("进火云洞后见到的那三个身影", "a")], "STORE FIRE"),
        ("支线漏了一段", "到了后面回想分支，你想补哪种？",
         [("去听渭河龙王那条线怎么收尾", "s"), ("去看看没找到的神话宝物", "c")], "CHAPTER STORE"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'FENGSHEN23S{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'FENGSHEN23_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="这里只记录在封神故事里，哪些路线、角色和宝物更能让你停下来。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="fengshenbang2023steam", title="封神榜2023", game_ids=["steam-2581570"],
    scope="FC Maker 2023年9月29日发行的 Steam Windows《封神榜2023》。以本体八个故事章节、支线、像素地图及道具菜单为范围。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "官方主名封神榜2023，对应 FC Maker 独立 PC 版本，与老主机、手机移植及封神榜题材其他作品分立。",
        "主线后段、九曲黄河阵等支线提供龙宫、洞室或基础道具的替换。少数道具与角色和支线关联，题面使用已遇到条件。",
        "选择集中于虚构的地图、整理、阅读、属性面板和剧情，不照抄攻略路径。",
    ],
    modes=[dict(id='default', label="封神榜2023 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
