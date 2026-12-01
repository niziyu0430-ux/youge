"""Dedicated questions for the original Windows edition of LEGO Jurassic World."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/352400/LEGO_Jurassic_World/?l=schinese'
PRIMA = 'https://primagames.com/eguides/lego-jurassic-world-eguide/console'
WALK = 'https://gamefaqs.gamespot.com/pc/119323-lego-jurassic-world/faqs/71998'
ACH = 'https://steamcommunity.com/achievements/352400'


def source(key, title, url, fact, limit, kind='firsthand'):
    return dict(id=f'LEGOJW_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam · 《乐高侏罗纪世界》Windows 本体', STEAM,
           '2015 Windows 原版 App 352400，官方简中宣传称《乐高侏罗纪世界》，超过两百篇简中评论，支持单人和本地分屏。',
           '游戏内无简中；不混其他恐龙游戏、掌机改编、电影后两部和付费角色包。', 'official_store'),
    source('LEGO', 'LEGO 原作页 · 四部电影、两座岛和恐龙',
           'https://www.lego.com/en-us/themes/jurassic-world/games/lego-jurassic-world',
           'TT 游戏改编前四部电影，可游玩积木三角龙、迅猛龙、细颚龙等角色，探索努布拉岛和索纳岛。',
           '限本体游戏，不问产品实物或现实物种工程。', 'official_product'),
    source('ACH', 'Steam · 四部章节、True Survivor 与恐龙成就', ACH,
           '成就核实第 5 章游客中心、第 6 章索纳岛、球形观光车峡谷、救病龙、自由模式双迅猛龙、红砖和剧情通关。',
           '只用于核实 PC 已实现的游戏目标，不依赖线上。', 'official_store'),
    source('PC', 'Windows PC 流程实录 · 四部电影章节和岛屿', WALK,
           'PC 关卡记录区分四部故事和自由探索，含圣迭戈码头、埃里克藏身处、翼龙笼、球形车峡谷、主题公园主街。',
           '不同章节和自由探索位置不合并；可重玩指已经通关的任务栏。'),
    source('GEAR', 'Prima 官方资料 · 故事人物不同积木能力', f'{PRIMA}/characters-vehicles/story-characters',
           '格兰特挖掘和拼骨，艾莉让积木植物生长，蒂姆走小通道和照暗处，莱克丝尖叫碎玻璃并可用电脑。',
           '只描述各自的游戏积木标记，不用于现实工具或系统。', 'official_support'),
    source('TRIKE', 'Prima 和 PC 实录 · 欢迎来到侏罗纪公园',
           f'{PRIMA}/walkthrough-movie-1/level-02-welcome-to-jurassic-park',
           '第 2 章有矮墙、积木苹果树、病三角龙变为可玩角色的过程；东北围场有可选的艾莉浇花骨件。',
           '积木的食物拼图不当成真实动物医疗。', 'official_support'),
    source('VISITOR', 'Prima 和 PC 实录 · 游客中心任务',
           f'{PRIMA}/walkthrough-movie-1/level-05-visitor-center',
           '剧情包含厨房、通风口、控制室和主厅；莱克丝和蒂姆有不同互动。',
           '游客中心关卡与岛上游客中心大厅分开。', 'official_support'),
    source('SORNA', 'Prima 官方资料 · 索纳岛翼龙笼', f'{PRIMA}/hub-challenges-isla-sorna/isla-sorna-aviary',
           '索纳岛翼龙笼可在入口窗边拍照，内区有翼龙投放点，且是单独生态区。',
           '只讲由游戏菜单已有项目激活的积木形象，无现实动物行为。', 'official_support'),
    source('WORLD', 'Prima 官方资料 · 新园区主街和自由区', f'{PRIMA}/hub-areas/jurassic-world',
           '开放区主街有岸边摄影点、可用莱克丝的街机、游客和救援点；另有创新中心与互动小动物区。',
           '与电影第 20 章主街故事任务有所区别，按照题面注明的自由区。', 'official_support'),
    source('HUB', 'Windows PC 实录 · 地图终端和分区', WALK,
           '激活地图点可在自由模式看区域收藏清单、传送到该点；努布拉岛包含旧公园及新园区，索纳岛跨第二、三部。',
           '只写已点亮、已开放的终端和区域。'),
    source('BASICS', 'Prima 官方资料 · 自由重玩、骨件和红砖',
           f'{PRIMA}/welcome-to-lego-jurassic-world/the-basics',
           '可重玩做过的任务；一关 10 骨件能拼骨架，琥珀开启新恐龙形式；化石查看器和侧区收集确实实现。',
           '与 PC 实录对照；不要混淆故事模式、Free Play 和新增移动版关卡。', 'official_support'),
    source('AMBER', 'Prima 官方资料 · 琥珀对应的恐龙形象', f'{PRIMA}/checklists/amber-bricks',
           '游客中心琥珀对应霸王龙，圣迭戈码头对应腕龙，球形车峡谷对应甲龙。',
           '限屏幕上的原版收藏品与模型开放，不涉及现实基因技术。', 'official_support'),
    source('DINO', 'LEGO 和 Prima · 恐龙自订台可改头尾和配色',
           f'{PRIMA}/welcome-to-lego-jurassic-world/the-basics',
           '游客中心和创新中心有积木恐龙自订台，可选解锁过的底模、头、尾、花纹、颜色，也可随机外形。',
           '仅在游戏预设零件格中拼形象，实际生态与基因并非操作对象。', 'official_support'),
    source('RED', 'Prima 和 Steam PC 亲玩 · 游客中心红砖',
           'https://steamcommunity.com/app/352400/discussions/0/5696507684098702946/',
           '可在努布拉岛游客中心查看和购买已找到的红砖效果；购得后 Extras 可开关。',
           '游戏里的颗粒货币与面板效果，不依赖作弊码、外部修改或真实付费。'),
    source('COOP', 'Windows 原版实录 · 两人本地分屏', 'https://www.youtube.com/watch?v=0WX_AIB1c1c',
           '本地两人同玩；到达同一画面或分开走可分别观察两个人物和分屏。',
           '单人主问题可通过换题回到同一玩法；无需网络。'),
    source('SPLIT', 'Windows 玩家实测 · 固定和动态分屏',
           'https://steamcommunity.com/app/352400/discussions/0/594820656449986524/',
           'PC 玩家记录原版 Options 的 Dynamic 和 Vertical；官方 Feral 另说明靠近合屏、固定竖分在部分关卡不能调。',
           '只问设置可用的本地游戏画面，无需修改配置。'),
]


GROUPS = [
    ('玩完一段还想去哪部电影', '用 PC 版实际已有的剧情重玩入口，比较接主线、回爱看的段落。', [
        ('旧公园游客中心或新园区主街', '游客中心和新公园主街都玩过。这次重开一段，你先去哪个？',
         [('游客中心，想再走一次旧公园那段', 'a'), ('新公园主街，想看看热闹场地改成积木是什么样', 'i')], 'PC BASICS LEGO'),
        ('失落的世界圣迭戈或第三部的翼龙笼', '只够重玩一关，选《失落的世界》的圣迭戈，还是第三部的翼龙笼？',
         [('圣迭戈，喜欢恐龙到了城市以后画面一下变了', 'a'), ('翼龙笼，想再走一遍那条高处路线', 't')], 'PC SORNA BASICS'),
        ('关园后救蒂姆和园区球车', '公园停摆救蒂姆那段和球形车峡谷都开着。现在想回去玩哪段？',
         [('回救蒂姆那段，想再看格兰特和莱克丝怎么配合', 'r'), ('选球车峡谷，想试试能不能把滚过的路线接顺', 't')], 'PC BASICS'),
    ]),
    ('遇到积木机关先换谁', '对应剧情及自由重玩确实具备的积木能力。', [
        ('看艾莉浇花或爬围场楼梯', '三角龙那关来到东北围场。你先让艾莉看看角落那株苗，还是先上围栏的梯子？',
         [('先看小苗，想知道这次花里会长出什么', 'i'), ('先上梯子，想尽快看清往下一间怎么走', 'f')], 'TRIKE GEAR'),
        ('游客中心玻璃柜与两株苗', '游客中心自由重玩。大厅那头有玻璃柜和小苗。你先换莱克丝开柜，还是找艾莉浇花？',
         [('换莱克丝，想看看已经能隔着玻璃看见的骨件', 't'), ('找艾莉，我想看看花长出来会带来什么', 'i')], 'VISITOR GEAR PC'),
        ('埃里克藏身处的稻草人和叶片', '重玩埃里克的藏身处，你先让格兰特找稻草人零件，还是换艾莉试试小岛上的积木苗？',
         [('先用格兰特，想把沿路发现的稻草人拼出来', 'f'), ('先换艾莉，想看看叶片长出来会通到哪', 'i')], 'GEAR PC'),
    ]),
    ('到了公共区域先看什么', '用已核实岛屿侧项衡量慢逛、先线索和地图观察。', [
        ('主街岸边照相和临近的街机', '到新公园主街的岸边。你先去拍照点，还是用莱克丝进旁边的街机玩一把？',
         [('拍照，想看看游戏把水边拍成什么样', 'a'), ('玩街机，难得走到正好能玩的地方', 'i')], 'WORLD GEAR'),
        ('索纳岛翼龙笼窗边或下台阶', '索纳岛翼龙笼入口窗边能拍照。你先停下来拍，还是下楼看翼龙活动区？',
         [('现在拍，想先留一张刚进门看到的', 'game_recording'), ('下楼找翼龙，想看靠近后还会出现什么', 'i')], 'SORNA'),
        ('病恐龙和继续地图探索', '在岛上自由逛时，碰到一只需要送吃的积木恐龙。你去找它缺的东西，还是先继续逛新区域？',
         [('找吃的，想先看看这只恐龙恢复后会做什么', 'r'), ('继续逛，想先把旁边那片没开的地图看完', 'i')], 'BASICS ACH'),
    ]),
    ('新琥珀要专门去拿吗', '对应 20 主关实际琥珀与独立重玩目标，不写攻略路径。', [
        ('球形车峡谷先拿甲龙或推进', '球形车峡谷的琥珀能开甲龙。刚错过它，你会等重玩补，还是现在还想再跑一遍？',
         [('以后补，我想先看这部电影后面的关', 'f'), ('再跑一遍，就想把新恐龙早点带出来玩', 'i')], 'AMBER PC BASICS'),
        ('为腕龙回圣迭戈或继续第三部', '圣迭戈码头还差腕龙的琥珀，第三部也能进了。你会先去哪？',
         [('回码头，想早点看腕龙进可选名单', 'f'), ('进第三部，想知道索纳岛这回是什么样', 'i')], 'AMBER PC'),
        ('游客中心补霸王龙或骨架最后一件', '游客中心同一关还少霸王龙琥珀和最后一件骨件。今天只找一个，先找什么？',
         [('找琥珀，我更想开一个可以上场的恐龙', 'i'), ('找骨件，想把已经差一点的骨架拼完', 'f')], 'AMBER BASICS VISITOR'),
    ]),
    ('自订台先改哪一件', '只问解锁后选用的积木部件、颜色和模型。', [
        ('迅猛龙原样或搭三角龙头', '迅猛龙和三角龙都开了。到了恐龙自订台，你会先保留迅猛龙原样，还是给它试个三角龙头？',
         [('先用原样，想保留记得最清楚的轮廓', 'a'), ('试个三角龙头，想看看两种积木拼起来像什么', 'creative_edit_trial')], 'DINO LEGO'),
        ('先挑尾巴配色还是随机', '新恐龙的底模选好了。你先从尾巴和花纹挑，还是点随机外观试一次？',
         [('自己挑，想慢慢把几样改成同一个样式', 'creative_edit_trial'), ('点随机，想先看看会跳出什么组合', 'i')], 'DINO'),
        ('先看效果或调好配色再出去', '自订台的形状已经满意，但身上的颜色还想改。你先出去看它走几步，还是再调好才出门？',
         [('先出去看看，想知道动起来颜色读不读得清', 't'), ('再调调，想先确认存的是我喜欢的颜色', 'creative_edit_trial')], 'DINO BASICS'),
    ]),
    ('回头补哪一种收藏', '区分红砖开关、骨件拼装与金砖活动。', [
        ('游客中心红砖终端或继续找金砖', '刚找到一个红砖。你马上回游客中心看看能开哪项效果，还是先继续在岛上找金砖？',
         [('回游客中心，想看看红砖对应什么新功能', 'management_status_review'), ('继续找金砖，脚下这片还有几个位置没走到', 'f')], 'RED BASICS HUB'),
        ('看完成骨架或找下一关缺件', '一关的十个骨件齐了。你去创新中心看整只骨架，还是直接补另一关还差的几件？',
         [('先看骨架，想知道完整模型长什么样', 'a'), ('去补另一关，想趁还记得换人的位置多找一点', 'f')], 'BASICS'),
        ('冲关卡的幸存者条还是缺的骨件', '重玩一关，True Survivor 还没拿过，也漏了骨件。这次你更愿意沿路收颗粒，还是绕去找骨件？',
         [('多收颗粒，想把幸存者那条进度填满', 'f'), ('找骨件，想知道上次错过的是哪块骨头', 'i')], 'ACH BASICS PC'),
    ]),
    ('下一站怎么到', '区分两岛和激活地图终端之后的 PC 自由探索行为。', [
        ('看区域清单或自己走主路', '努布拉岛的地图点已经亮了。你想先打开收藏清单，还是顺主路自己逛一段？',
         [('先看清单，想知道这片还差哪一项', 'management_status_review'), ('顺路逛，想走到哪就停在哪', 'i')], 'HUB'),
        ('飞回旧公园还是继续索纳岛', '已经有离开索纳岛的直升机。你现在回旧公园，还是在这边再看一个没逛过的区域？',
         [('回旧公园，想去熟悉的游客中心收一下奖励', 'f'), ('留索纳岛，看到还有一块没进去的地', 'i')], 'PC HUB RED'),
        ('传送主街或沿单轨过来的路慢逛', '主街的地图点能传送了。今天想回那里找拍照点，你直接跳过去，还是从附近走过去？',
         [('直接传送，想快点到那块找位置', 'f'), ('自己走过去，也想看看路上还有什么没见过', 'i')], 'HUB WORLD'),
    ]),
    ('两个人在公园怎么走', '主问可单玩完成的任务，替换专门问实际同屏分工和分屏。', [
        ('选配套人物或先用喜欢的人', '自由重玩时可以换人。你先选能做眼前机关的角色，还是先用最喜欢的恐龙走一段？',
         [('先选能动机关的，想把要补的那段早点打开', 'f'), ('先用喜欢的恐龙，想看看它走进老场景是什么样', 'a')], 'BASICS GEAR LEGO'),
        ('同屏固定竖分或动态', '双人逛园时常一人看路、一人收颗粒。可调分屏的话，你会选固定竖分，还是靠近时合回一屏？',
         [('固定竖分，自己那边画面保持不动比较好认', 'navigation_information_review'), ('选动态，两人走到一起时我想看同一幅画面', 'b')], 'COOP SPLIT'),
        ('两人都换迅猛龙或分开选', '双人自由模式里，朋友想两人都换成迅猛龙。你跟着换，还是留一个能做别的机关的角色？',
         [('也选迅猛龙，想一起看两个积木恐龙怎么走', 'b'), ('留不同角色，碰到别的机关时就不用来回换', 'y')], 'ACH COOP GEAR'),
    ]),
    ('电影变成积木后最记得什么', '回顾本体真实改编片段，比较角色、环境和手感。', [
        ('三角龙醒来与球车追逐', '最先记起的是三角龙恢复后能自己操作，还是球形观光车滚过峡谷？',
         [('三角龙，记得第一次换成它时视角和步子变了', 'a'), ('球形车，记得画面转到侧面后那一段手感', 't')], 'TRIKE PC'),
        ('蒂姆过小通道或舞台回到圣迭戈', '哪个场面更像你记得的积木版？蒂姆钻厨房小通道，还是霸王龙进圣迭戈街道？',
         [('厨房小通道，喜欢小角色能走出不一样的路', 'i'), ('圣迭戈街道，突然回到城里那个画面很难忘', 'a')], 'VISITOR PC'),
        ('艾莉照顾恐龙或莱克丝查电脑', '想起旧公园那队，你更愿意再看艾莉照看三角龙，还是莱克丝在游客中心动电脑？',
         [('看艾莉，喜欢积木恐龙和人一起出现在画面里', 'r'), ('看莱克丝，喜欢这一关终于给她一个能解的机关', 'i')], 'TRIKE GEAR VISITOR'),
    ]),
    ('哪张岛图更容易认出', '围绕索纳岛和努布拉岛游戏地标的不同画面。', [
        ('老游客中心大门和新创新中心', '努布拉岛哪处最容易凭画面认出来？旧游客中心，还是新园区的创新中心？',
         [('旧游客中心，记得外面那道门和整座旧馆的样子', 'a'), ('创新中心，总想起在那儿翻过的积木恐龙骨架', 'management_status_review')], 'HUB DINO BASICS'),
        ('索纳翼龙笼窗和主街热闹', '留一张无字截图，你会选索纳岛翼龙笼的窗边，还是新公园主街的人群？',
         [('翼龙笼窗边，最喜欢从高处看里面的空场地', 'a'), ('主街，更愿意留那个有人逛来逛去的画面', 'r')], 'SORNA WORLD'),
        ('圣迭戈码头与岛上埃里克藏身处', '能给朋友画两笔指路，你会画圣迭戈的大船，还是第三部埃里克的藏身处？',
         [('大船，记得从码头一路走到了什么位置', 'navigation_information_review'), ('藏身处，喜欢突然遇到那块躲得很深的地方', 'i')], 'PC'),
    ]),
    ('哪件收集更想留个记录', '通过模型、已完成评级和实地摄影回忆成果。', [
        ('十件拼出骨架和一次高评价', '拼出一只新骨架和拿到一关 True Survivor，你更想留哪张结算图？',
         [('骨架，想留住最后一件拼上以后的样子', 'a'), ('True Survivor，想记自己这关收到了多少', 'game_recording')], 'BASICS ACH'),
        ('补到甲龙或自己改出的一只', '第一次在球形车峡谷拿到甲龙，和第一次做出喜欢的自订恐龙。你更愿意给朋友看哪个？',
         [('甲龙，想让对方知道我是在哪段游戏找到的', 'i'), ('自订的，觉得那套头尾搭起来很像自己的作品', 'creative_edit_trial')], 'AMBER DINO'),
        ('拍照点的照片或救了三角龙', '回看岛上之前做过的项目，你更记得一张拍好的照片，还是那只终于恢复的积木恐龙？',
         [('照片，想再看它抓到了哪一幕', 'game_recording'), ('恐龙，最记得它从地上站起来的样子', 'r')], 'BASICS TRIKE'),
    ]),
    ('为什么还会回这个公园', '用选关、看收藏和真实同屏回顾玩家继续投入的理由。', [
        ('去新园区街机或找错过的骨架件', '隔了一阵再进游戏，你更想回新公园岸边玩会儿街机，还是补游客中心漏下的骨件？',
         [('街机，想随便玩一小段就好', 'pace_flexible'), ('去补骨件，最惦记那只还没拼全的骨架', 'f')], 'WORLD VISITOR BASICS'),
        ('两人不同任务和一起走一条线', '回想本地分屏，你更爱两人分开找不同东西，还是并排走完整个剧情段落？',
         [('分头找，各自碰到东西再说给对方听', 'y'), ('一起走，喜欢那一段从开始到结束都一起看见', 'b')], 'COOP SPLIT'),
        ('回最熟的电影或继续逛少去的一座岛', '现在只想再玩一会儿，你选重温最熟的电影关，还是去平时较少逛的那座岛？',
         [('重玩熟关，想回去看看记得很清楚的那个场面', 'a'), ('去少逛的岛，想知道下个转角还有什么', 'i')], 'LEGO BASICS HUB'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'LEGOJWPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'LEGOJW_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按 2015 年 Steam Windows 本体里自己玩过的电影或游览区回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='legojurassicworldpc', title='乐高侏罗纪世界', game_ids=['steam-352400'],
              scope='2015 Windows Steam LEGO Jurassic World 四部本体剧情、两岛自由探索、积木角色和本地分屏。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['中文商店宣传用“乐高侏罗纪世界”，可保留原名和“乐高 侏罗纪世界”搜索。Steam 简中评论超过 200，本体未标简中。',
                               '恐龙自订指用游戏零件调造型、颜色和花纹；故事之后的自由模式与开放游览区、收藏和两人本地玩法都有独立证据。',
                               '12 道专属与 4 道通用题，最多补 2 道。每个专属位安排两道替换。'],
              modes=[dict(id='default', label='乐高侏罗纪世界 · Steam PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
