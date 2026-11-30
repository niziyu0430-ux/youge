"""Child of Light Windows base-game scenes and source references."""

from question_authoring import SIGNALS, pack


PREFIX = 'COL256290'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports,
        'limits': limits,
    }


SOURCES = [
    reference('BUILD', 'Steam Windows 本体公开分支记录', 'https://steamdb.info/app/256290/depots/',
              'store_build_history', ['Steam App 256290', 'public build 11369709', '独立 DLC 与本体 depot'],
              '只用于本体和公开版本确认。'),
    reference('MANUAL', 'Ubisoft《Child of Light》PC 说明书', 'https://store.steampowered.com/manual/256290/',
              'official_manual', ['飞行、萤火虫致盲减速与治疗', '行动条 WAIT／CAST、打断、换人和道具',
                                  '技能点、星尘、宝石、地图传送、收集页读手记'],
              '以 PC 原版通用机制为准；场景不假设某一按键、困难模式回复或背包数量。'),
    reference('UBI', 'Ubisoft 原版本体实玩回顾',
              'https://news.ubisoft.com/en-gb/article/32TlEeo39WwUq6ht5qU01N/this-week-at-ubisoft-mario-rabbids-sparks-of-hope-postlaunch-content-revealed-green-game-activations-coming-later-this-month',
              'publisher', ['欧若拉醒在雷姆利亚', '水彩、押韵对白和原声', '实时行动条与两人战斗、可更换成员'],
              '只用同页《Child of Light》部分。'),
    reference('WALK', 'Ubisoft 主程序员 Brianna Code 原版演示', 'https://www.youtube.com/watch?v=2sNxZ7wcXyI',
              'developer_gameplay', ['场景探索、行动条和技能树实机'],
              '早期官方演示；与正式 PC 手册交叉核对，不据此确定版本数值。'),
    reference('EARLY', 'Duck McSouls 实玩：开篇与萤火虫', 'https://quacksouls.github.io/aurora/doc/girl-and-firefly.html',
              'firsthand_gameplay', ['欧若拉开篇的剧情和技能', '可绕开或接触的暗影生物', '萤火虫与行动条'],
              '只使用实玩记录的本体行动，不采用推荐配置或攻略答案。'),
    reference('OCULI', 'SLTE 原版实玩：奥库利宝石与槽位',
              'https://www.arrpeegeez.com/2015/09/child-of-light-walkthrough-oculi.html',
              'firsthand_gameplay', ['同一宝石在武器、护甲、饰品的用途不同', '钻石等宝石及合成选择'],
              '只使用具体效果方向，避开不同品质的数值。'),
    reference('CHAPEL', 'SLTE 原版实玩：旧修道院',
              'https://www.arrpeegeez.com/2015/09/child-of-light-walkthrough-part-two-old.html',
              'firsthand_gameplay', ['换色装置、彩窗水晶、萤火虫', '战后解锁飞行'],
              '以实际机关为背景；不写固定解法、boss 优化步骤。'),
    reference('SWITCH', '原版实玩记录：旧修道院的箱子、门和蓝色开关',
              'https://www.neoseeker.com/child-of-light/faqs/867359-walkthrough.html',
              'firsthand_gameplay', ['箱子压开关、蓝色灯光开关', '飞行前暂时够不到的高处'],
              '只用于交叉确认场景，不采用攻略路线或支线推荐。'),
    reference('NOTES', '实机收集演示：十六份手记位置', 'https://www.youtube.com/watch?v=m3mjhvDSCyI',
              'firsthand_gameplay', ['修道院镜头与飞行手记', '荆棘树、风车、悬崖和月亮神殿的手记'],
              '只采用本体现成场景，不引用手记原文。'),
    reference('WELL', 'Duck McSouls 实玩：深井与菲恩', 'https://quacksouls.github.io/aurora/doc/deep-dark-well.html',
              'firsthand_gameplay', ['菲恩在井边加入并有元素法术', '井中不同元素敌人'],
              '略去实玩者用了 DLC 石像的配队。'),
    reference('MAGNA', 'Duck McSouls 实玩：鼠村与玛格纳', 'https://quacksouls.github.io/aurora/mice-and-magna/',
              'firsthand_gameplay', ['罗伯特的减速、露贝拉治疗防异常、欧若拉技能', '玛格纳体内蛛网和可找支线宝库'],
              '人物和场景属于本体；不照搬攻略搭配和数值。'),
    reference('VILLAGE', 'Duck McSouls 实玩：卡皮利村的支线', 'https://quacksouls.github.io/aurora/capilli-village/',
              'firsthand_gameplay', ['先发现寻猪和清蛛任务，去向不同', '露贝拉的异常保护、欧若拉的群体斩击'],
              '以已经接到任务和已经有技能为题面条件。'),
    reference('TRADE', 'Duck McSouls 实玩：卡皮利与阿道夫交换线',
              'https://quacksouls.github.io/aurora/capilli-adolphus/',
              'firsthand_gameplay', ['跨地点交换苹果、铲子、提灯与金块', '地图可回访问及交还寻猪任务'],
              '不把完成支线的具体步骤当答题知识。'),
    reference('TRISTIS', 'Olizandri 实机：悬崖上找到崔斯提斯', 'https://www.youtube.com/watch?v=SaVV2CgTUfI',
              'firsthand_gameplay', ['露贝拉的马戏团线索', '崔斯提斯在悬崖支路加入', '神殿方向另有正路'],
              '只用加入发生前玩家可自由走的路线与事后回顾。'),
    reference('TOWER', 'Duck McSouls 实玩：镜子与黑塔', 'https://quacksouls.github.io/aurora/highest-of-high/',
              'firsthand_gameplay', ['诺拉带欧若拉穿镜、诺克斯揭晓', '昂格斯帮她出狱', '崔斯提斯的加速和护甲'],
              '剧情固定，不将其写成能改变剧情的选项。'),
    reference('ART', 'Ubisoft 对《光之子》画风与音乐的说明',
              'https://www.ubisoft.com/en-us/company/about-us/our-brands/child-of-light',
              'publisher', ['原版概念画进入游戏、互动绘本和诗歌表达'],
              '音乐相关回顾与 UBI 同用，不复述原作对白。'),
    reference('ZH', 'Xbox 简体中文《光之子》官方商店',
              'https://www.xbox.com/zh-CN/games/store/44ck5ywj5lml5a2q44cl/9NP1LC5MX609',
              'official_store', ['简体中文角色名欧若拉及萤火虫微光'],
              '只查中文角色名，不据此判断 Windows 游戏的功能或语言选项。'),
]


SLOTS = [
    ('行动条', '区分把握施法窗口、稳住出手和主动更换配合。', [
        ('怪物的头像刚进施法区。轮到欧若拉了：快斩来得及，蓄力的光术可能赶不上。你选哪招？',
         'MANUAL UBI ZH', [('快斩，争取打断这招', 't'), ('用光术，试试这套打法能不能打成', 'b')]),
        ('轮到露贝拉，敌人那一招快放出来了。她能来得及防御，队友也正缺血。怎么选？',
         'MANUAL MAGNA', [('先防御，下一轮再补血', 'y'), ('先治疗，试着赶在它前面出手', 'i')]),
        ('两只怪都进了施法区。欧若拉能用群斩，也能赶得上先打其中一只。你先怎么打？',
         'MANUAL VILLAGE', [('用快招，先卡掉最早要出的那招', 't'), ('试群斩，看能不能一起打断', 'i')]),
    ]),
    ('萤火虫的光', '区分补给、改变战斗节奏及继续探索。', [
        ('萤火虫的光还剩一点。一名队友缺血，一只怪快到施法区。你先照谁？',
         'MANUAL EARLY ZH', [('照队友，先补一点血', 'y'), ('照怪物，把它在行动条上拖慢', 'f')]),
        ('路上是只可以绕开的暗影怪，萤火虫还有光。欧若拉走到它跟前，你想怎么过？',
         'MANUAL EARLY', [('让萤火虫照住它，欧若拉绕过去', 'w'), ('让欧若拉碰上它，进一场战斗', 't')]),
        ('暗处能看见一串许愿光点，萤火虫的光快用完了。去路也清楚，你会怎么安排？',
         'MANUAL', [('绕一点去收光点，给萤火虫充满', 'c'), ('先沿路走，让它慢慢自己恢复', 'w')]),
    ]),
    ('场上换人', '区分保留熟悉成员、用角色专长解局和按状态调整。', [
        ('深井里欧若拉还在场，菲恩有法力，露贝拉也能继续治疗。另一位你想留谁？',
         'MANUAL WELL MAGNA', [('换菲恩进来，用他的元素法术', 'b'), ('留露贝拉，照熟悉的节奏补血', 'h')]),
        ('玛格纳体内，露贝拉和罗伯特都能上。你想让场上多一个治疗，还是多一个能拖慢怪的队友？',
         'MANUAL MAGNA', [('留露贝拉，让她补血和护队友', 'y'), ('换罗伯特，用他的减速抢行动', 'b')]),
        ('离开黑塔后，崔斯提斯已经学会加速和护甲。要跟欧若拉上场的是他或露贝拉，你选谁？',
         'MANUAL TOWER', [('换上崔斯提斯，试试加速和护甲', 'i'), ('留露贝拉，继续熟悉的治疗配合', 'h')]),
    ]),
    ('宝石与槽位', '区分即时配装、合成尝试与长期培养。', [
        ('你有一颗蓝宝石，武器和护甲都有空槽。这一段想把它装在哪儿？',
         'MANUAL OCULI', [('放武器上，给攻击带一点水属性', 'b'), ('放护甲上，让角色更抗水属性攻击', 'y')]),
        ('红、蓝、绿宝石都只有一颗，混在一起能合钻石。要合，还是先分给队友用？',
         'MANUAL OCULI', [('合成钻石，试试它放在槽位里的效果', 'i'), ('先分着用，眼下能配出不同元素', 'y')]),
        ('露贝拉有一颗钻石可装。护甲槽会帮她攒经验，饰品槽会缩短施法。你选哪个？',
         'MANUAL OCULI MAGNA', [('放护甲槽，把这段的经验多攒一点', 'g'), ('放饰品槽，看治疗能不能更早出手', 'b')]),
    ]),
    ('升级和星尘', '区分继续推进能力、尝试分支和长线留存。', [
        ('欧若拉的技能点只够点一次，强化快斩和解锁群斩都亮了。你点哪边？',
         'MANUAL VILLAGE MAGNA', [('继续练快斩，把常用招做强', 'g'), ('点群斩，下一仗试新的出手方式', 'i')]),
        ('露贝拉升了一级。治疗能升，防异常的技能也能点。你想先强化哪项？',
         'MANUAL VILLAGE MAGNA', [('升级治疗，先把常用一招补好', 'g'), ('点防异常，给露贝拉多一种帮忙方式', 'b')]),
        ('你在雷姆利亚捡到一份永久加血的星尘。欧若拉和常上场的队友现在都能用。给谁？',
         'MANUAL EARLY', [('给欧若拉，继续培养这趟旅程的主角', 'r'), ('给常上场的队友，把队伍的短板补一补', 'y')]),
    ]),
    ('飞行与岔路', '区分发现新方向、收集线索和顺着当前旅程前进。', [
        ('旧修道院里刚学会飞。门外能继续走，雕像上方还有破开的屋顶。你先飞去哪？',
         'CHAPEL NOTES', [('飞上屋顶看看，找悬在那儿的东西', 'w'), ('先飞出修道院，沿新开的路走', 'q')]),
        ('你穿过荆棘树。树梢上方还能飞，高处有张飘着的手记，前面也能继续。先去哪？',
         'MANUAL NOTES', [('飞高一点，先把那张手记收齐', 'c'), ('从树旁接着往前，回来再找手记', 'w')]),
        ('回到能传送的雷姆利亚地图。你漏过修道院高处的手记，卡皮利村也有接过的委托。先回哪？',
         'MANUAL NOTES VILLAGE TRADE', [('回修道院，补那张飘在高处的手记', 'c'), ('回卡皮利村，继续接过的委托', 'q')]),
    ]),
    ('机关和灯光', '区分先看对应关系、靠试按理解和先走已通路径。', [
        ('旧修道院的彩窗旁有四枚水晶，另一头有换颜色的机关。你先动哪边？',
         'CHAPEL MANUAL', [('先认水晶颜色和位置，再去转机关', 'p'), ('用萤火虫先试照一枚，跟着反应找规律', 'i')]),
        ('修道院里看见一个能用萤火虫点亮的蓝色开关，原来的楼梯也还能走。你先试哪边？',
         'SWITCH MANUAL', [('先去照蓝开关，看看会打开哪里', 'p'), ('先走原来的楼梯，沿已经看清的路前进', 'q')]),
        ('还没学会飞，修道院里有一道需要推箱压机关的门，附近有个暂时够不着的高处。你先做什么？',
         'SWITCH MANUAL', [('先把箱子推到机关上，试试门会不会开', 'p'), ('记住高处的位置，再处理门', 'w')]),
    ]),
    ('雷姆利亚的委托', '区分优先跟角色、清理委托和回到主路。', [
        ('卡皮利村里你接了两份委托。猪跑去了前面，院子里的蜘蛛在旧森林。先处理哪件？',
         'VILLAGE TRADE', [('继续往前，顺路找飞猪阿喀琉斯', 'w'), ('先回旧森林，给菲恩的爷爷清蜘蛛', 'q')]),
        ('在玛格纳体内，罗伯特想找的宝库还没看到，前面也还能继续清蛛网。你先找哪边？',
         'MAGNA', [('拐过去找宝库，跟完罗伯特的委托', 'r'), ('继续往心脏那边清蜘蛛', 'q')]),
        ('到了通往月亮神殿的悬崖。露贝拉还在找弟弟，神殿的路也能走。先去哪？',
         'TRISTIS NOTES', [('离开正路去找马戏团和她弟弟', 'r'), ('先上神殿，把主线这一段继续走下去', 'q')]),
    ]),
    ('走过的地图', '区分收集、空中路线与水彩空间。', [
        ('刚学会飞的那次，你在旧修道院绕了一圈。最想重看的是哪段？',
         'CHAPEL NOTES ART', [('从雕像旁升起来，发现高处原来还能走', 'w'), ('回头看彩窗、光和屋顶的样子', 'a')]),
        ('你飞过风车，也拿到过那里的手记。想到那一段，最记得的是哪件事？',
         'NOTES UBI', [('找飘着的纸，补上手记集里的空格', 'c'), ('飞过风车时，转动的机械和水彩背景', 'a')]),
        ('你用地图回过旧区域，也翻过已经拾到的手记。现在更想重做哪件？',
         'MANUAL NOTES', [('回老地方，找之前没飞进去的小路', 'w'), ('打开手记页，再读一读那些留在路上的故事', 's')]),
    ]),
    ('剧情片段', '区分留下人物线索、回味场景和记住成长。', [
        ('诺拉领欧若拉穿过镜子，后来才揭晓她是诺克斯。回想这一段，你最想重看哪边？',
         'TOWER UBI', [('她开口劝欧若拉回家时，留下了哪些线索', 's'), ('欧若拉和同伴告别时，她当时是什么心情', 'r')]),
        ('昂格斯帮欧若拉出了牢笼。如果再看黑塔这一段，你会把注意力留在哪？',
         'TOWER ART', [('看昂格斯明明在守塔，后来为什么放她出去', 's'), ('看她离开牢笼后，塔里那片暗处怎么画的', 'a')]),
        ('你读过欧若拉从奥地利的家来到没了光的雷姆利亚。回想开场，最放不下的是哪一幕？',
         'MANUAL UBI ART', [('她在陌生地方醒来，想弄明白自己怎么到了这儿', 's'), ('一开场像打开水彩画册，想再看一眼那个世界', 'a')]),
    ]),
    ('队友的旅程', '区分角色关注、养成和从任务改看世界。', [
        ('露贝拉终于在悬崖边找到崔斯提斯。你后来也用过兄妹俩。最想再体验哪部分？',
         'TRISTIS MAGNA TOWER', [('看他们在马戏团旧地重逢的那段对白', 's'), ('试试崔斯提斯的辅助怎么配露贝拉的治疗', 'b')]),
        ('你带过菲恩下井，也在后面的战斗留过他。最记得他哪一面？',
         'WELL MAGNA', [('井边遇见他，才知道他担心的村人', 'r'), ('后面学到几种元素法术，开始有不同用法', 'g')]),
        ('你跑过阿道夫的交换委托。后来记起提灯和金块，最有意思的是哪件事？',
         'TRADE', [('老地方的几个人，原来能被一串交换串起来', 's'), ('来回去过几座地方，重新看到了走过的地图', 'w')]),
    ]),
    ('绘本和战斗回顾', '区分记住画风、音乐、人物和战斗反馈。', [
        ('再想起雷姆利亚，你先记起欧若拉的主题旋律，还是她在没了光的地方找回家的路？',
         'UBI ART', [('飞着飞着又听见她主题那段旋律', 'a'), ('没了光的地方，欧若拉还在找回家的路', 'r')]),
        ('你打过玛格纳体内的蜘蛛，也读过他心脏为什么被缠住。回想这一段，最想再看什么？',
         'MAGNA UBI', [('看清掉蛛网后，这位巨人怎么让旅程继续', 's'), ('回去试试另一种方法卡住蜘蛛的出手', 'f')]),
        ('你既记得萤火虫照亮岔路，也亲手用它让敌人的头像慢下来。再玩时最想练哪一手？',
         'MANUAL UBI EARLY', [('用光去探藏在暗处的路', 'w'), ('练照光的时机，把怪物的行动往后拖', 't')]),
    ]),
]


def authored_slot(number, scene, design_purpose, rows):
    variants = []
    variants_with_keys = zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)
    for index, (variant_key, (text, refs, choices)) in enumerate(variants_with_keys):
        start = (number + index - 1) % len(choices)
        ordered = choices[start:] + choices[:start]
        variants.append({
            'key': variant_key,
            'text': text,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in refs.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': design_purpose,
            'interpretation_boundary': '选项以自己遇到过的本体场景为准，解释玩法取舍和偏好。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.child-of-light-pc', '光之子', ['steam-256290'],
    'Windows 原版 · 主线与支线',
    [authored_slot(i, *row) for i, row in enumerate(SLOTS, 1)],
    notes=(
        'Steam App 256290，Windows 公开 build 11369709，原版单人可做的一套题。',
        '从萤火虫和旧修道院到后期，并有角色支线；后期题可换成较早的本体情境。',
        '以游戏里已有行动和已经体验的机制为条件；无扩展内容、联网交换和二人同玩要求。',
    ),
)]
