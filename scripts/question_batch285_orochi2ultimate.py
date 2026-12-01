"""Questionnaire for the Windows Steam WARRIORS OROCHI 3 Ultimate Definitive Edition."""

from question_authoring import SIGNALS, pack


PREFIX = 'ORO1879330'
CN_MANUAL = 'https://dlassets-ssl.xboxlive.com/public/content/0df2d376-db18-47bf-a2f3-b221612aed3e/GameManual/984f89f2-064b-40e7-853d-68d2352b0445/zh-CN/index.html'
PC_RUN = 'https://steamcommunity.com/sharedfiles/filedetails/?id=2835190343'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', '光荣特库摩：Steam《无双大蛇２ 终极版》简中商店页',
              'https://store.steampowered.com/app/1879330/?l=schinese', 'developer',
              ['Windows 发行、简中名称、原版故事与前后日谈、无限、对抗、真·无双战场和收录内容'],
              '仅用于 App 1879330。'),
    reference('BUILD', 'SteamDB：Windows 公开构建',
              'https://steamdb.info/app/1879330/depots/', 'store_build_history',
              ['public build 9422288 于 2022-09-05 发布'],
              '构建号区别于游戏内版本。'),
    reference('PATCH', '光荣特库摩：Steam 1.0.0.1 更新日志',
              'https://www.gamecity.ne.jp/orochi2/ultimate/update-info/index.html', 'developer',
              ['Steam 版 1.0.0.1，简繁中文无限模式及素材炼金修正'],
              '只用 Steam 小节和公开构建。'),
    reference('PC', '光荣特库摩：Steam 简中 Web 手册',
              'https://www.gamecity.com.tw/manual/orochi2u/sc/index.html', 'developer',
              ['Steam 界面与操作；部分联机规格不支持，游戏内容另见同作手册'],
              '单机问卷使用 PC 实录核对共享界面。'),
    reference('CAMP', '光荣特库摩：简中完整手册，故事与养成',
              CN_MANUAL, 'developer',
              ['阵地光阵、酒家、友好度、三个出击位、装备、道具、炼化、转生、声音测试'],
              'Xbox 官网同标题说明书。仅引用 Steam 实录可交叉确认的单机通用内容。'),
    reference('MODES', '光荣特库摩：简中完整手册，自由、决斗和鉴赏室',
              CN_MANUAL, 'developer',
              ['自由共享成长、决斗卡与预设、无限模式秘境和要石、鉴赏室及配色'],
              '只使用 Steam 也有的本地菜单。'),
    reference('EDITOR', '光荣特库摩：真·无双战场编辑说明',
              CN_MANUAL, 'developer',
              ['本地更换武将、台词、背景音、测试及信息时间轴'],
              '题目使用本地编辑和测试。'),
    reference('HISTORY', '光荣特库摩：无双大蛇系列回顾中的本篇与终极版事件',
              'https://gw.gamecity.ne.jp/orochi3/history.html', 'developer',
              ['本篇三人初遇辉夜姬；玉藻前、神镜、伏羲、应龙与天帝的前后日谈'],
              '只取无双大蛇2及本作终极版小节。'),
    reference('GAUNTLET', '光荣特库摩：无限模式与五人阵地',
              'https://www.gamecity.ne.jp/orochi2/ultimate/mode-unlimited3.html', 'developer',
              ['仙女的召唤和委托、素材炼金、阵形和素材'],
              '仅用单机营地/收集。'),
    reference('DRAGON', 'Windows 中文图文实录：无限模式',
              'https://www.3dmgame.com/gl/3855629_5.html', 'firsthand_gameplay',
              ['多个秘境、要石、瘴气、龙穴、逃脱地点及阵形'],
              '核对 PC 同版实例。'),
    reference('RUN', 'Steam PC 解锁实录：主线、支线和改写版',
              PC_RUN, 'firsthand_gameplay',
              ['上田城、洞口、手取川与改变后夷陵；安倍晴明、应龙、九尾狐等招募'],
              '关卡顺序以 PC 记录为准；不同地区名称采用中文实录。'),
    reference('EARLY', '中文版实际故事第 1 集录像',
              'https://www.youtube.com/watch?v=GadV_YHt7Y0', 'firsthand_gameplay',
              ['妖蛇讨灭战、夷陵、上田城和洞口的中文名称'],
              '用来核对章节与文本。'),
    reference('ACHRUN', 'Steam PC 成就实录：支线、镜像、配色与编辑测试',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=2851197510', 'firsthand_gameplay',
              ['六至八章事件、宛城红叶、兖州霞、镜像的九尾身份、转生、配色与本地编辑'],
              '仅比较故事和界面目标。'),
    reference('ACH', '光荣特库摩：Steam 游戏成就',
              'https://steamcommunity.com/achievements/1879330', 'developer',
              ['初次召唤、仙女委托、定制服装颜色、转生和对抗模式的实际功能'],
              '只用 Steam 成就支持共同玩法。'),
    reference('DLC', '光荣特库摩：Steam 版已收录的服装、壁纸、背景音乐',
              'https://www.gamecity.ne.jp/orochi2/ultimate/dlc/', 'developer',
              ['Steam 内置壁纸、服装、背景音，包括《友谊长存》《妖蛇来袭》《神镜世界》《仙界》'],
              '采用明确随 Steam 版预装的项目。'),
    reference('DUEL', '光荣特库摩：三对三与四张秘技卡片',
              'https://www.gamecity.ne.jp/orochi2/ultimate/mode-duel.html', 'developer',
              ['补助与特殊等四类秘技卡、四张卡和本地电脑对手'],
              '采用 Steam 的本地功能。'),
]


SLOTS = [
    ('下一段故事选哪关', '用正式版实际开放的主线、改变版和支线考察回到地图后的选择。', [
        ('刚过夷陵，第一章的上田城和洞口同时亮了。今晚只够打一关，你先去哪？',
         'RUN EARLY CAMP', [('去上田城，先看王元姬和张辽怎样入队', 'o'),
                             ('去洞口，想见见徐晃身边那拨人怎么出场', 's')]),
        ('手取川过关，夷陵的“改变后”亮了。你会回去看黄忠这条线，还是继续第一章没完的主线？',
         'RUN CAMP', [('回夷陵，想把黄忠的另一段经历接上', 's'),
                      ('走主线，想先打开下一批故事关卡', 'g')]),
        ('阵地已出现宛城和兖州的支线线索。你先跟贾诩和龙隼聊红叶，还是先去问绫音他们有关霞的事？',
         'ACHRUN RUN CAMP', [('先去问红叶，想看龙隼原来的同伴怎么进到这里', 'o'),
                              ('先去问霞，想先看绫音这条线', 's')]),
    ]),
    ('这一点友好度怎么补', '用酒家、出击阵容和友好度画面比较关系投入。', [
        ('王元姬和辉夜姬的友好度还差一点。你去阵地酒家办宴会，还是让两人一起进三人队？',
         'CAMP RUN', [('先办宴会，想尽快看到阵地里的新对话', 'f'),
                      ('让她们一起过关，想边走剧情边熟悉这对搭档', 'o')]),
        ('手上多了一份武将的“缘”。你会在友好度一览里给他升一格，还是留着，先用现有三人队去过关？',
         'CAMP GAUNTLET ACHRUN', [('现在用，想尽快补上这一段关系', 'o'),
                                  ('先留着，想用过关慢慢把三人练熟', 'g')]),
        ('结算提示友好度刚升。你会打开友好度情报看谁变了，还是回阵地听特定搭档有没有新对话？',
         'CAMP ACHRUN', [('看友好度情报，想弄清到底升了谁', 'f'),
                         ('去听对话，想知道两个人现在会怎么说话', 's')]),
    ]),
    ('成长点给谁', '比较经验分配、转生和成长玉的不同决定。', [
        ('司马昭已经快升一级，王元姬刚加入。阵地里这批累积经验值，你分给谁？',
         'CAMP RUN', [('给司马昭，我想把一直在用的人先练到下一档', 'g'),
                      ('给王元姬，想快点把新队员带去实际试试', 'i')]),
        ('马超到了 100 级。你想让他转生回 1 级换第二项技能，还是暂时留在满级？',
         'CAMP ACHRUN ACH', [('转生，想看看这次重新养能配出什么', 'b'),
                             ('先留满级，常用的人保持现在这样更省心', 'h')]),
        ('给转生后的辉夜姬分成长玉时，体力和敏捷都还能加。你先加哪一项？',
         'CAMP STEAM ACHRUN', [('先加体力，想让她的状态更稳定', 'h'),
                               ('先加敏捷，我更在意用她走图快一点', 'b')]),
    ]),
    ('到阵地武器店做哪笔', '用武器炼化、抽奖和素材炼金的实际菜单探查取舍。', [
        ('武器店里，马超旧武器的属性能炼到新武器上，但旧武器会消失。你现在炼，还是两个都留着？',
         'CAMP PC', [('现在炼，想把顺手的属性留在新武器上', 'b'),
                     ('都留着，以后可能想换回那件旧的', 'c')]),
        ('回阵地时带回了抽奖券，手里也有买武器的石头。你先抽一次，还是先买给指定的武将？',
         'CAMP ACH', [('先抽，想看看武器会到谁手里', 'i'),
                      ('先买，已经有一位老队员排在清单上', 'q')]),
        ('无限模式带回了一批素材。都能制作时，你更想炼一件新武器，还是炼一颗能加属性的宝珠？',
         'GAUNTLET CAMP PATCH', [('炼武器，想直接完成一件新装备', 'c'),
                                 ('炼宝珠，想把新属性接到手头那件上', 'b')]),
    ]),
    ('无限模式回阵地后', '用最初五人阵容、仙女菜单及阵形做具体选择。', [
        ('第一次开无限模式，只能先选五人。你会以故事模式常用的武将为主，还是留几席给没练过的人？',
         'GAUNTLET MODES RUN', [('带常用的人，想先熟悉秘境和龙穴', 'h'),
                               ('挑几位生面孔，想看看不熟的角色凑一起什么样', 'i')]),
        ('带着武将的“缘”回到无限模式阵地。你先找仙女招募新队员，还是先接一项宝石委托？',
         'GAUNTLET MODES ACH', [('先召唤，想让刚遇到的那位真正进队', 'o'),
                               ('先接委托，想给下一趟秘境定个目标', 'q')]),
        ('无限模式昨晚刚解锁一个新阵形。三个阵形位已填满，你想换进去试一轮，还是先练旧阵形等级？',
         'GAUNTLET MODES DRAGON', [('空一个位置试新的，想看看五人面板会怎么变', 'i'),
                                  ('先练旧阵形，已经用了一阵，想看到下一级', 'g')]),
    ]),
    ('秘境里见好就收吗', '从出口、要石和失控秘境选择不同探索程度。', [
        ('无限模式的龙穴已开出出口，图上还留着宝箱。你这趟先出去，还是再绕去拿箱子？',
         'MODES GAUNTLET DRAGON', [('先出去，把这趟秘境结算下来', 'h'),
                                  ('再绕一段，来这一趟也想收点稀有素材', 'c')]),
        ('秘境选单里，相邻格已能进，也可以花 5 个要石更换内容。你走原来的格，还是花石头换？',
         'MODES DRAGON', [('走原格，想把要石留给再远一点的位置', 'y'),
                          ('换内容，想看看会换成哪组武将', 'w')]),
        ('选单刷出失控秘境，旁边有普通秘境。你现在想去哪个？',
         'MODES DRAGON', [('进失控秘境，想试试变化后能开出什么', 'i'),
                          ('走普通秘境，这次想按原先的几格稳稳过完', 'q')]),
    ]),
    ('真·无双战场先改什么', '用关卡编辑、台词和测试三个本地操作。', [
        ('想改一张已打过的《上田城之战》。开真·无双战场时，你会先换出场武将，还是先换背景音乐？',
         'EDITOR RUN ACHRUN', [('先换武将，想看平时遇不到的人凑在一关', 'i'),
                               ('先换音乐，想给同一张图换个气氛', 'a')]),
        ('编辑战场的台词页，既能换成已有台词，也能自己写一句没配音的。你会先选哪种？',
         'EDITOR PC ACHRUN', [('换一句已有的，想保留人物原来的声音', 's'),
                              ('写一句新的，想做出只属于这一关的对话', 'a')]),
        ('真·无双战场测试跑完一轮。你先看信息时间轴修一句提示，还是直接留稿下次再玩？',
         'EDITOR ACHRUN', [('先看时间轴，想查刚才哪条提示出现早了', 'f'),
                           ('先留稿，想过两天再回来看看这关好不好玩', 'h')]),
    ]),
    ('三人出击前停一下', '从出击成员、外观和决斗卡片做三种明确的菜单选择。', [
        ('故事模式选关时，常用三人组和推荐成员都能用。第一次到洞口，你想带谁？',
         'CAMP RUN EARLY', [('用推荐成员，想听切合这一关角色的台词', 's'),
                           ('用自己的三人组，想继续养正在练的队员', 'g')]),
        ('故事通关后，已在鉴赏室给马超改了颜色。下次选他出击，你用原配色还是自订配色？',
         'CAMP MODES ACHRUN ACH', [('用原配色，想看当年开场时那个熟悉的他', 'h'),
                                   ('用自订配色，想让这队有自己的样子', 'a')]),
        ('单人决斗装好三名武将，第四张秘技卡还空着。你会塞一张熟悉的补助卡，还是试一张特殊卡？',
         'DUEL MODES ACH', [('放补助卡，想让这套预设保持熟悉的节奏', 'h'),
                            ('放特殊卡，想试试它能不能搭出新玩法', 'b')]),
    ]),
    ('这段故事最忘不了谁', '用妖蛇开篇、神镜和应龙回忆核对故事体验。', [
        ('回想最早的妖蛇篇，你更想重看辉夜姬第一次出现，还是看司马昭、马超和竹中半兵卫最早并肩的场面？',
         'HISTORY CAMP EARLY', [('看初见辉夜姬，想重温时间倒回来那一下', 'w'),
                               ('看最初的三人，想起性格不同的人怎么相处', 'o')]),
        ('讲到远吕智是怎么来的，你更记得应龙的原来身份，还是伏羲他们回到仙界的那段？',
         'HISTORY RUN STEAM', [('记得应龙，想看他后来怎么成了远吕智', 's'),
                               ('记得仙界，想再看这个故事早年的世界是什么样子', 'w')]),
        ('看完玉藻前篇后，你更想回看众人被困在神镜里，还是她露出九尾狐真身的时候？',
         'HISTORY RUN ACHRUN', [('重看进神镜，记得那一段让人一时分不清里外', 'p'),
                               ('重看九尾现身，想再看她的身份怎样被揭开', 's')]),
    ]),
    ('无限模式哪件事想再来', '回顾首召、第一处出口和连续游玩的进度感。', [
        ('回想第一趟秘境，最想再经历找到逃脱龙穴的那一下，还是回阵地找仙女第一次召唤武将？',
         'GAUNTLET DRAGON ACH', [('重体验第一个出口，当时一看到就松了口气', 'f'),
                                ('重体验第一次召唤，队伍终于多了个认识的人', 'o')]),
        ('翻无限模式的进度，你更想补一趟五个战场相连的秘境，还是把仙女没完的委托继续做掉？',
         'MODES ACH ACHRUN', [('做五场相连的秘境，想把第一眼觉得太长的路线走完', 't'),
                             ('补仙女的委托，想把阵地清单整理干净', 'q')]),
        ('无限模式走到第四层后，你更想回想第一次遇见浑沌，还是回看自己当时选的那五个人？',
         'RUN MODES CAMP', [('记得见到浑沌，想重看一路走到底的那一幕', 's'),
                           ('记得自己选的人，换一两个又会是另一种玩法', 'b')]),
    ]),
    ('鉴赏室先看哪页', '用实际收录项目比较武将、系列梗概、壁纸和BGM动机。', [
        ('进鉴赏室时，你先开辉夜姬那一页，还是先开《大蛇世界》读系列故事？',
         'MODES STEAM HISTORY', [('先看辉夜姬，想从最喜欢的角色开始', 'r'),
                                 ('先读《大蛇世界》，想把散着的故事接起来', 's')]),
        ('想换壁纸时，终极版里可选《妖蛇来袭》和《友谊长存》。现在想放哪张？',
         'DLC STEAM MODES', [('《妖蛇来袭》，想留着游戏开场的气氛', 'a'),
                             ('《友谊长存》，这次想看熟悉的角色待在一起', 'o')]),
        ('在声音测试里回听终极版配乐，你会先点《神镜世界》，还是先听《仙界》？',
         'DLC CAMP STEAM', [('听《神镜世界》，想起镜里分不清真假的那段', 's'),
                            ('听《仙界》，想再待一会儿那片地方的气氛', 'a')]),
    ]),
    ('通关后补哪件没完的事', '以解锁后的镜像、九尾狐支线或稀有卡回顾长线目标。', [
        ('终章过后能选神镜获得后的旧关。你更想去找九尾留下的化身，还是切回旧版本看最初的剧情？',
         'ACHRUN CAMP RUN', [('去找化身，想把以前掠过去的细节找出来', 'c'),
                             ('切回旧版，想重看第一次还不知道真相的那段', 's')]),
        ('小田原城结局后，你更想找阵地里的人开启九尾狐后续，还是切到自由模式给应龙换队友？',
         'ACHRUN RUN MODES', [('问阵地里的人，想看看九尾单独出来的故事', 's'),
                              ('去自由模式，想试个原来没用过的三人组合', 'i')]),
        ('故事里收了不少武将卡。你更想回去补没收的稀有秘技卡，还是用现有卡去整理决斗预设？',
         'DUEL MODES ACHRUN', [('补几张稀有卡，想把空着的格填满', 'c'),
                               ('整理预设，想让现在这些卡先用得顺手', 'b')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按《无双大蛇２ 终极版》PC 已经历的章节和本地模式作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.warriors-orochi-2-ultimate-pc', '无双大蛇２ 终极版', ['steam-1879330'],
    'Windows Steam 1.0.0.1 Definitive Edition',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'App 1879330，Windows public build 9422288（2022-09-05），游戏版本 1.0.0.1。',
        '中文为《无双大蛇２ 终极版》。英文发行名 WARRIORS OROCHI 3 Ultimate Definitive Edition。',
        '场景均为这款 Steam 版可用的本地体验。原版妖蛇故事和《终极版》追加的神镜、前日谈分别设题。',
    ),
)]
