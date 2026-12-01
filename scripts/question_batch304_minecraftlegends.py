from question_authoring import SIGNALS, pack


PREFIX = 'ML1928870'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('SITE', 'Minecraft Legends Steam Windows 正式商品', 'https://store.steampowered.com/app/1928870/?l=schinese', 'developer', '正式发行、Windows、战役和联机合作。', '标准版本不含附送外观包。'),
    reference('BUILD', 'Steam Windows 公开构建 12895632', 'https://steamdb.info/app/1928870/depots/', 'store_build_history', '最后公开 Windows 客户端构建日期 2023-12-07。', '游戏内挑战和商城内容有各自的上线日期。'),
    reference('END', 'Mojang 最终内容与开发结束说明', 'https://www.minecraft.net/en-us/article/lost-legends-snow-vs-snouts', 'developer', '2024-01-10 停止新增内容；已发行内容和合作功能保留。', '免费挑战与基础战役分别处理。'),
    reference('UPDATE', 'Mojang 最大一次标题更新', 'https://www.minecraft.net/en-us/article/play-minecraft-legends-biggest-update', 'developer', '无畏青蛙、女巫、炼药锅、自定义种子、起始悦灵、坐骑开关。', '只用已发布功能。'),
    reference('CUSTOM', 'Mojang 自定义战役与地图更新', 'https://www.minecraft.net/en-us/article/a-major-update-and-new-lost-legend', 'developer', '自定义资源、世界大小、地图标记、序幕后村庄快速旅行。', '自定义选项按当前建图界面可见时使用。'),
    reference('CN', 'Mojang 官方简体中文标准版介绍', 'https://www.minecraft.net/zh-hans/store/legends-standard-edition', 'developer', '主世界、猪灵、战役伙伴、不同体型傀儡及单人游戏。', '游戏隶属 Legends 独立产品。'),
    reference('GATHER', 'Mojang 官方主世界探索手册', 'https://www.minecraft.net/en-us/article/the-overworld-minecraft-legends', 'developer', '命运之井、村庄喷泉资源箱、地图矿物、悦灵箱及加速小麦和弹跳蘑菇。', '资源箱奖励取决于本局村庄或箱子内容。'),
    reference('HERO', 'Mojang 英雄与同伴界面', 'https://www.minecraft.net/en-us/article/the-hero-minecraft-legends', 'developer', '鲁特琴、歌本、悦灵、召集能力、命运之井改良，坐骑与同伴。', '只用游戏界面和虚构同伴。'),
    reference('TIPS', 'Mojang 官方战役功能说明', 'https://www.minecraft.net/en-us/article/minecraft-legends-campaign-tips', 'developer', '铁矿和煤改良、召回伙伴、村箱青金石、首次唤醒傀儡和地图井屋。', '不复写战术或武器使用。'),
    reference('MOUNT', 'Mojang 官方五种坐骑介绍', 'https://www.minecraft.net/es-mx/article/what-your-minecraft-legends-mount-says-about-you', 'developer', '马、大嘴鸟、老虎、甲虫和青蛙的不同移动特点。', '坐骑以已经发现且可用为前提。'),
    reference('MOBS', 'Mojang 主世界昔日对手和新朋友', 'https://www.minecraft.net/en-us/article/when-old-foes-become-new-friends', 'developer', '苦力怕、僵尸、骷髅成为战役伙伴。', '保留同伴与剧情，不使用操作性战术。'),
]


SLOTS = [
    ('命运之井先添什么', '看玩家给采集、库容和悦灵的建设资源安排先后。', [
        ('命运之井还剩空地，海晶石只够做一个改良。你先开采铁，还是扩大仓库？', 'HERO TIPS GATHER',
         [('开采铁，想尽快用上要铁的新项目', 'q'), ('扩仓库，多挖一会儿也能把东西带回去', 'y')]),
        ('手上的改良资源够加悦灵，也够开采煤。你先做哪边？', 'HERO TIPS',
         [('加悦灵，想让手头几件采集和盖房一起做', 'y'), ('开采煤，想试还没拿到的那种资源路线', 'w')]),
        ('命运之井附近的改良位快满了。你给已有储量加成留位，还是选一项新的伙伴功能？', 'HERO GATHER',
         [('留给储量，想让一直做的几个项目少补几次货', 'y'), ('开新伙伴，想看看还能遇见哪种同伴', 'o')]),
    ]),
    ('村庄和资源箱', '看玩家先赴需要的村庄、找免费箱或从附近采集。', [
        ('序幕过后能传去村庄。你缺青金石，先去开喷泉旁的箱子，还是顺路采手边的木石？', 'CUSTOM GATHER TIPS',
         [('先开箱，想把这趟最缺的资源补上', 'q'), ('先采手边的，去下一站前不想白过这片地', 'y')]),
        ('地图上两个村都可到，一个常给你缺的物资，另一个还没见过。你先去哪？', 'GATHER TIPS CUSTOM',
         [('去熟村，先补手头已经排好的资源', 'y'), ('去新村，想看看当地的箱子和地形', 'w')]),
        ('喷泉箱补过了，远处还有悦灵箱，眼前也有能采的矿。你下一站选什么？', 'GATHER TIPS',
         [('去找悦灵箱，想看看这次会开出什么', 'c'), ('留在眼前叫悦灵采矿，能先补确定缺的东西', 'q')]),
    ]),
    ('歌本管两摊事', '看玩家在采集悦灵、建造悦灵和地图资源点之间的选择。', [
        ('木头和石料都缺，悦灵只够先采一包。手边两种都有，你先放哪？', 'HERO GATHER',
         [('先收木头，我现在正想搭通往下一处的小路', 'q'), ('先收石料，想给接下来要做的改良备一些', 'y')]),
        ('看见没解锁的新矿，歌本里已能采木石。你先回井里开改良，还是把手边这批采完？', 'HERO TIPS GATHER',
         [('回井边，想早点试试这次发现的矿', 'w'), ('采完再走，想把原本缺的材料补齐', 'q')]),
        ('在河边可以叫悦灵搭一座桥，地图上也有一条陆路。你是搭桥过去，还是先走陆路看看？', 'HERO GATHER',
         [('先搭桥，想给回到这一区时留一条顺路', 'y'), ('先走陆路，想看看绕过去会找到什么', 'w')]),
    ]),
    ('和谁一起跑主世界', '看玩家选坐骑时更在意移动选择、熟悉感还是发现。', [
        ('无畏青蛙已经找到，眼前隔着水。常骑的马也在，你换坐骑吗？', 'UPDATE MOUNT GATHER',
         [('换青蛙，想试跳下去以后怎么接着游', 'i'), ('留马，从熟悉的岸边绕一圈也挺顺手', 'h')]),
        ('去开山边的悦灵箱，甲虫能攀墙，大嘴鸟能滑翔。两种都已找到，你想带谁？', 'MOUNT GATHER',
         [('选甲虫，想从正面上山看看高处有什么', 'w'), ('选大嘴鸟，想看离开高地时怎么一路滑下去', 'a')]),
        ('草原里已有老虎可骑，路上也有加速小麦。想试一趟快的，你怎么选？', 'MOUNT GATHER',
         [('换老虎，想看它在开阔地能跑多顺', 't'), ('留原坐骑，试着沿有加速小麦的路过', 'i')]),
    ]),
    ('同伴的家和队伍', '看玩家探索新伙伴、熟悉同伴和界面功能的排序。', [
        ('骷髅老家和僵尸老家都能到，还没正式结盟。你先去谁那里看看？', 'MOBS HERO GATHER',
         [('先去骷髅家，想看看这群熟面孔怎么成了朋友', 's'), ('先去僵尸家，想把很有辨识度的草帽伙伴带回来', 'r')]),
        ('女巫已成同伴，也能盖炼药锅。你先让新同伴跟着走一段，还是先试新建筑？', 'UPDATE CN',
         [('先带女巫，想看看她跟原来的同伴待在一起', 'o'), ('先盖炼药锅，想看看新建筑放出来的效果', 'f')]),
        ('召集来的傀儡还没全回来，召唤点可以用召回；眼前也能补一个新伙伴。你先点哪项？', 'TIPS HERO',
         [('先召回，想带原来的同伴接着走', 'o'), ('先加新伙伴，想试这回能多带谁', 'g')]),
    ]),
    ('地图上等着两处新发现', '看玩家先解锁稀有同伴、旧结构还是更方便的探索方式。', [
        ('第一次看到沉睡的初代傀儡，井边还没做对应改良。你先回井，还是接着逛这一带？', 'TIPS HERO GATHER',
         [('回井，想把刚发现的新同伴尽早唤醒', 'q'), ('接着逛，先认清这一带还有没有别的东西', 'w')]),
        ('已经解锁特殊塔的收集能力。地图上有塔，也有从没过去的生物群系。你先去哪？', 'TIPS GATHER',
         [('去看那座塔，这次想把空着的收集栏补上', 'c'), ('去新地带，想看看地图边缘是什么样', 'w')]),
        ('新村离井很远。你想在这一带建井屋，还是先用已经开放的村庄传送点？', 'TIPS CUSTOM GATHER',
         [('建井屋，下几趟想从离这里近的地方出发', 'y'), ('用村庄传送，先摸清另一边的地形', 'w')]),
    ]),
    ('自定义战役怎么开', '看玩家在世界种子、开局帮助与新规则之间怎么选。', [
        ('开自定义战役时，你想填旧世界种子，还是随机一张？', 'UPDATE CUSTOM SITE',
         [('用旧种子，想看看换开局条件后哪些地方变了', 'f'), ('用随机种子，想要一张从没走过的地图', 'w')]),
        ('自定义战役能提高起始悦灵数量，也能改开局资源。你先调哪一项？', 'UPDATE CUSTOM',
         [('调悦灵，想一开始就试几件事并行', 'i'), ('调资源，想让自己的第一个改良早点开', 'y')]),
        ('自定义档可以开关坐骑，也能调悦灵箱出现多少。你想先改哪种规则？', 'UPDATE CUSTOM',
         [('先改坐骑，想看常走的地形能不能换个玩法', 't'), ('先改箱子，想让出门找资源有点不同', 'c')]),
    ]),
    ('自己走或一起跑图', '看玩家选择合作分工、地图交流和进度节奏。', [
        ('朋友第一次进合作战役。你想和他一起找村，还是各看一片再会合？', 'SITE END GATHER',
         [('一起找村，想边走边听他看到什么', 'o'), ('分开看，两边能早点把附近资源摸清', 'y')]),
        ('两个人都在村庄旁，一个想回井做改良，一个想找新坐骑。这会儿你想跟哪边？', 'SITE HERO MOUNT END',
         [('回井，先用好积下来的资源', 'y'), ('找坐骑，刚好一起去看没走过的那片', 'o')]),
        ('能选大厅角色的自定义对局里，你想标成建造者，还是探索者？', 'CUSTOM UPDATE',
         [('选建造者，想让其他人知道我会先看建设', 'y'), ('选探索者，想让队友知道我会多查地图', 'w')]),
    ]),
    ('谁让你记住了这趟', '回顾村民、傀儡与老对手的身份变化。', [
        ('第一次把苦力怕当同伴时，你记得它的老样子，还是看它和傀儡排成一队的那刻？', 'MOBS HERO CN',
         [('想到了老样子，熟悉的角色站到了我这边很特别', 'r'), ('记得站在一起，难得看到两群伙伴同队', 'o')]),
        ('走过一个新村，你印象更深的是喷泉和村民，还是第一次用村庄箱解了资源缺口？', 'GATHER TIPS',
         [('记得喷泉，想到回村就先想到那块地', 'h'), ('记得开箱，那一趟终于知道资源还能这么拿', 'f')]),
        ('想起初代傀儡，你更愿意重温找到它，还是看把它唤醒之后第一回跟在身边？', 'TIPS HERO GATHER',
         [('记得找到时，没想到地图这边会躺着个大家伙', 'w'), ('记得唤醒后，陪了一段路才觉得是新同伴', 'r')]),
    ]),
    ('回看用过的坐骑', '回顾玩家通过坐骑看到过的路线和走法。', [
        ('大嘴鸟滑翔那趟，你更记得往下看的景色，还是第一次滑到原本够不着的地方？', 'MOUNT GATHER',
         [('记得景色，从空中看这张图完全是另一种样子', 'a'), ('记得新落点，当时才想到还能从这里过去', 'w')]),
        ('骑甲虫过山，你最想再看山脚的起点，还是再试当时才摸顺的那段攀爬？', 'MOUNT HERO GATHER',
         [('看山脚，原路看过来才觉得那面山挺特别', 'w'), ('再试攀爬，我想把直上和绕路的时机摸清', 't')]),
        ('无畏青蛙给你印象最深的是过水，还是跳出高处时周围都变了的画面？', 'UPDATE MOUNT BUILD',
         [('过水，原来隔河的资源也能顺路去拿', 'y'), ('跳起来的画面，这个坐骑一眼就认得出来', 'a')]),
    ]),
    ('哪些安排最后有效', '回顾玩家通过系统反馈、连续成长或合作实现目标。', [
        ('命运之井第一次做满了几项改良，你最想回看解锁的清单，还是搭出来的采集组合？', 'HERO TIPS GATHER',
         [('看清单，想把一直没开出来的那几项记下', 'c'), ('看组合，想弄清多出的悦灵最后各做了什么', 'f')]),
        ('一起玩的那趟，你更记得和朋友找到新村，还是建完一个需要一起备料的项目？', 'SITE END GATHER',
         [('记得找到村，一路看到的东西马上能说给他听', 'o'), ('记得项目，两个人分头弄的物资终于接在一起', 'y')]),
        ('用自定义档加过起始悦灵后，你更想回顾刚开图的变化，还是用相同种子做一次对照？', 'BUILD UPDATE CUSTOM',
         [('想回看变化，第一次做两处采集时就感觉不同', 'f'), ('想开同种子对照，想跑一遍再比较得准一点', 't')]),
    ]),
    ('再回主世界想做什么', '回顾玩家被收藏、地形和共玩的哪一种内容吸引。', [
        ('再开旧档，你想找还没开过的悦灵箱，还是回去看看常传送的那个村？', 'GATHER CUSTOM',
         [('找悦灵箱，想把地图上还没逛过的角落补完', 'c'), ('去熟村，喜欢直接跳到已经认得的喷泉旁', 'h')]),
        ('下回想和朋友开一张地图，你想保留上次的种子，还是让他和你一起随机？', 'UPDATE END SITE',
         [('用旧种子，两人记得路线可以换着负责', 'o'), ('一起随机，想听他第一眼看到什么地形', 'w')]),
        ('回想刚接触传奇时，你更想再练一遍把伙伴召回，还是换个没试过的坐骑跑同一段？', 'TIPS MOUNT HERO',
         [('练召回，想把这个面板用得更顺手', 't'), ('换坐骑，想看原有路线还能怎么走', 'i')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key, 'text': prompt, 'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《我的世界：传奇》标准版中已开放的模式、伙伴与当前地图作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.minecraft-legends', '我的世界：传奇', ['steam-1928870'],
    'Windows Steam 标准版（public 12895632，最终内容范围）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 1928870，Windows 2023-04-18 发售。公开客户端构建 12895632（2023-12-07）。',
           'Mojang 于 2024-01-10 宣布不再增加内容；题目采用既有标准战役、合作和自定义模式。',
           '以当前地图可用的坐骑、升级和伙伴为准。'),
)]
