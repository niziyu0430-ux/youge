from question_authoring import SIGNALS, pack


PREFIX = 'RR885970'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STORE', 'SEGA 简中商品页', 'https://store.steampowered.com/app/885970/?l=schinese', 'developer', '重制版战役、重绘地图、商人和扩展产品范围。', '题目使用重制版原版帝国战役。'),
    reference('BUILD', 'Steam Windows 正式构建 8081527', 'https://steamdb.info/app/885970/depots/', 'store_build_history', '2022-01-25 公开版，简体中文与免费图形包分开。', '以公开构建而非 2.0.3 旧分支为准。'),
    reference('PATCH', 'Feral 的 2.0.5 发行公告', 'https://steamcommunity.com/app/885970/discussions/0/3198120360739315028/', 'developer', '2.0.5 Windows 当前正式规则。', '不用模组内容。'),
    reference('MAN', 'Feral Windows 手册 2.0.5', 'https://www.feralinteractive.com/en/manuals/rometwremastered/2.0.5/windows_stm/?access=a1v7prglda', 'developer', '维多利亚教程、代理中心、城镇列表、财政与家族、地图叠层和镜头书签。', '只采用帝国战役界面。'),
    reference('FAQ', 'Feral Windows 2.0.5 常见问题', 'https://www.feralinteractive.com/en/faqs/rometwremastered/2.0.5/windows/', 'developer', '开局可选经典和重制规则、立刻开启阵营选项、免费图形包。', '默认题面采用重制预设。'),
    reference('SEGA', 'SEGA 重制改动清单', 'https://support.sega.com/hc/en-gb/articles/360018818818-TOTAL-WAR-ROME-REMASTERED-FAQ', 'developer', '新增商人、地图叠层、代理中心、快捷清单、中立阵营与 UI 缩放。', '仅帝国战役的阵营。'),
    reference('RULES', 'Feral 重制版正式规则开关文档', 'https://github.com/FeralInteractive/romeremastered/blob/main/documentation/data_file_guides/toggles.md', 'developer', '商人、单格合并货物、自动治理、人口、酒馆稳定、教育和代理人。', '只问可在游戏内设定的规则或本体表现。'),
    reference('CITY', 'Feral 城市、文化与交易正式规则', 'https://github.com/FeralInteractive/romeremastered/blob/main/documentation/feature_guides/Battle_and_Campaign_Formulae.md', 'developer', '文化秩序、人口、卫生、田地、陆海贸易和港口。', '不用代码推算或固定数值。'),
    reference('BUILDING', 'Feral 建筑的产出与文化说明', 'https://github.com/FeralInteractive/romeremastered/blob/main/documentation/data_file_guides/EDB.md', 'developer', '港市、文化设施、健康、贸易和难以更换的建筑。', '只使用正式地图已有的民事设施。'),
    reference('PLAY', 'Prima 的重制版 PC 实玩', 'https://primagames.com/gaming/total-war-rome-remastered-beginners-guide-tips', 'firsthand_gameplay', '商人、外交交易权、城市自动管理、人口和治安。', '只取战役经营。'),
    reference('TRADE', 'PC 商人和贸易路线实况', 'https://www.youtube.com/watch?v=Sn60gz52h6w', 'firsthand_gameplay', '交易货物、陆海贸易界面和商人收益。', '不采用固定收益。'),
    reference('MERCHANT', 'PC 商人三种摆放方式实玩', 'https://www.youtube.com/watch?v=-CWtD-vk5lA', 'firsthand_gameplay', '距离、资源价值、贸易协议、专营。', '只问实际游戏收益面板。'),
    reference('CAM', 'PC 本篇战役开局首选阵营实玩', 'https://primagames.com/gaming/total-war-rome-remastered-best-factions-guide', 'firsthand_gameplay', '三罗马家族、努米底亚、迦太基和塞琉古地图。', '始终在帝国战役。'),
    reference('HOUSES', '三家开局的城市与地名', 'https://steamcommunity.com/sharedfiles/filedetails/?id=1339012241', 'firsthand_gameplay', '卡普阿、墨萨那等三家罗马开局的聚落。', '只核对重制版保留的初始地名，结合重制实玩。'),
    reference('INTRO', 'Windows 重制版开场影片实录', 'https://www.youtube.com/watch?v=q_xOvt3_XzY', 'firsthand_gameplay', '尤利乌斯、其他罗马家族及迦太基等选页开场。', '只使用开场表现。'),
]


SLOTS = [
    ('商人第一站', '比较重制版商人的派遣方式、收益和开支。', [
        ('市场招来第一个商人。你先去城里经营多种货，还是直接在一格货物上做专营？', 'PLAY TRADE RULES MERCHANT',
         [('进城，想先看看几样货一起能赚多少', 'y'), ('挑一格，想把看中的那样货做熟', 'b')]),
        ('商人可去近处的一般货物，也能多走几回合去高价货源。你先去哪？', 'MERCHANT RULES',
         [('去近处，先有一笔能马上进账的收入', 'q'), ('去远处，想看看合不合算', 'w')]),
        ('场上同一种货有高数量格，外交列表里也有一项贸易权待谈。你先派商人还是先谈贸易权？', 'RULES PLAY MERCHANT',
         [('先派商人，把已经看见的那一单做起来', 'q'), ('先谈贸易权，想让后面多几处可以买卖', 'y')]),
    ]),
    ('城市第一笔款', '围绕人口、秩序和港口的建设排序。', [
        ('一座城离人口升级还差一些，面板也提示卫生吃紧。你先添农田，还是先上改善卫生的建筑？', 'CITY BUILDING PLAY',
         [('先农田，想让现在的城早点跨过人口门槛', 'g'), ('先卫生，人口再涨也要让城撑得住', 'y')]),
        ('地中海港城的贸易有起色，下一笔预算够升港口或扩建市场。你把钱放哪儿？', 'CITY BUILDING TRADE',
         [('升港口，想让海上的贸易先跑起来', 'y'), ('扩市场，想看城里的贸易和商人还能做什么', 'b')]),
        ('城镇列表里一座城掉秩序，另一座已经能升总督府。这回合的钱先给谁？', 'CITY PLAY MAN',
         [('给掉秩序的城，先把它手头的麻烦处理了', 'y'), ('升总督府，想先把能开的下一档建设打开', 'g')]),
    ]),
    ('总督和文化怎么管', '从治理开关、异文化城镇和教育作取舍。', [
        ('重制规则允许你管没有总督的城。你会保留这个选项，还是开现实治理，把那座城留给自动管理？', 'FAQ RULES PLAY',
         [('保留重制规则，我想自己定那座城先建什么', 'y'), ('用现实治理，想把注意力放在有总督的几座城', 'q')]),
        ('切到城镇详情，文化差异和税收都在拉低秩序。你先降游戏税率，还是先安排能改善秩序的本方设施？', 'CITY RULES PLAY BUILDING',
         [('先降税，想这回合就让秩序好看一点', 'f'), ('先排设施，想把城往长期经营的方向改', 'y')]),
        ('罗马城升级后，能建学院，也能把钱投向市场。你这轮先做哪件？', 'RULES BUILDING CITY',
         [('先建学院，想看看总督以后会长出哪些特长', 'g'), ('先扩市场，眼下交易还没排起来', 'y')]),
    ]),
    ('回合前先查什么', '用重制汇总界面比较城市、商人、追随者的管理次序。', [
        ('几位商人报回收益。结束回合前，你先开代理中心清点人，还是先在地图上找货源？', 'MAN SEGA RULES',
         [('先清点商人，弄清谁还没开始挣钱', 'y'), ('先找货源，想看看还有哪段路没试过', 'w')]),
        ('两位家族成员可以调换随从，城镇列表也有新提示。你先调随从，还是先去那座城？', 'MAN SEGA',
         [('先换随从，想把这个总督的专长凑得更顺', 'b'), ('先看提示，想弄清城镇这一回合卡在哪', 'q')]),
        ('这回合刚结束，几条消息一起刷新。你先过一遍消息栏，还是从财政与家族页看当期账？', 'MAN SEGA PLAY',
         [('先读消息，看看哪件事突然有了下文', 's'), ('先查账，记一下收支到底变了多少', 'f')]),
    ]),
    ('重绘地图怎么使用', '通过地图层、标签和镜头书签辨别看图习惯。', [
        ('看重制的西西里，你先开地图信息叠层看各地，还是拉近跟着海岸走一圈？', 'STORE MAN SEGA CAM',
         [('先开叠层，想知道港城都落在哪些区', 'y'), ('先沿海岸看，想把岛和港口的样子记下来', 'a')]),
        ('城市标签把意大利的画面挤满了。你调小标签继续经营，还是先关标签看看地图？', 'MAN STORE',
         [('调小，城名还在，查城更方便', 'y'), ('先关，想把山、河和海岸看清', 'a')]),
        ('重制版镜头能存书签。第一个位置，你留给来回办事的首府，还是喜欢看的远方海峡？', 'MAN STORE',
         [('存首府，回合开始时查城快很多', 'y'), ('存海峡，想随时回来看看那一片', 'a')]),
    ]),
    ('新战役怎么开', '辨别教程、规则预设和阵营解锁偏好。', [
        ('回到帝国战役齿轮页，你想整套用重制规则，还是保留商人、把熟悉的一项调回经典？', 'FAQ RULES',
         [('用整套，想看看重制后的节奏有什么差别', 'i'), ('混着用，只换自己喜欢的几处', 'b')]),
        ('开新档能先玩三家罗马，也能打开全部本体阵营。你是慢慢解锁，还是直接选别的一家？', 'FAQ SEGA CAM',
         [('慢慢开，想让可选名单跟着进度长出来', 'c'), ('全打开，想从不常玩的阵营重新看地图', 'w')]),
        ('用尤利乌斯开新档。你想让维多利亚带着重走教程，还是直接从帝国战役开始？', 'MAN PLAY CAM',
         [('跟维多利亚走一遍，把不熟的菜单先摸清', 't'), ('直接进，遇到哪里不懂再看说明', 'i')]),
    ]),
    ('商路和地图信息', '从交易权、港口回报和游戏内外交界面辨别目标。', [
        ('外交面板里，对方愿谈贸易权，也能谈交换地图。你这次先提哪项？', 'PLAY TRADE SEGA',
         [('先提贸易权，想让来往的商品早点有收入', 'y'), ('先换地图，想看看边远城市和货物的位置', 'w')]),
        ('重制贸易数据里，一座港城陆路在涨，海路还不多。你先查现成商路，还是去城镇建设页看可升的港口？', 'CITY TRADE MAN',
         [('先查商路，想知道钱现在从哪儿来', 'p'), ('看港口，想找还能增加航线的建设', 'y')]),
        ('商人中心里两个人留在同一个有货的地区。你想让其中一人试邻区，还是比较现有位置的收益？', 'MAN RULES MERCHANT',
         [('到邻区，想把不同货物也看一遍', 'w'), ('先比较，想把这两笔收入的差别弄懂', 'f')]),
    ]),
    ('本篇地图先去哪看', '在起始家族、首府和开幕镜头中呈现实际下一个操作。', [
        ('西庇阿开局有卡普阿和墨萨那。你先查本土首府，还是看看西西里的港城？', 'HOUSES CAM MAN STORE',
         [('先看卡普阿，想从首府开始安排这一轮', 'q'), ('先看墨萨那，想弄懂岛上的生意怎么往大陆接', 'w')]),
        ('迦太基开场讲完后，画面回到地中海。你先用镜头看海两边的城市，还是开城镇清单逐个过账？', 'INTRO CAM MAN',
         [('先看地图，想知道这个阵营的城分散在哪儿', 'w'), ('先过账，想弄清哪座城能先把收入撑起来', 'y')]),
        ('尤利乌斯档重开，消息栏里还有元老院的新差事。你读完先点开任务页，还是回到首府看看这轮缺什么？', 'MAN CAM INTRO',
         [('先点任务页，想知道元老院接下来要我做什么', 's'), ('先看首府，我想先把这几回合的城养顺', 'y')]),
    ]),
    ('商人用熟以后', '回顾重制新增代理带来的是人、路线还是信息。', [
        ('第一位商人终于有了稳定进账。现在回想，你更记得他跑过的路，还是第一次看到收入抬起来？', 'MERCHANT TRADE PLAY',
         [('记得路线，有些城要不是他我根本不会去看', 'w'), ('记得进账，数字证明那次调动没白忙', 'f')]),
        ('同一位商人先跑小货，又换值钱货。你还记得的是找到那个货源，还是账上第一次体现出区别？', 'MERCHANT TRADE RULES',
         [('记得货源，在地图上突然找到更稀罕的一格', 'c'), ('记得差值，总算知道自己之前少算了什么', 'p')]),
        ('重制版用过代理中心后，老存档最让你记得的是总算找得到所有商人，还是城镇清单一眼能看完？', 'MAN SEGA',
         [('记得商人终于不容易丢了，知道每个人都去哪儿', 'q'), ('记得城镇全在一个清单里，能逐城接着办事', 'y')]),
    ]),
    ('城市养成里留下的记忆', '回顾人口升级、新财政与治理的反馈。', [
        ('在帝国战役升过一次总督府后，哪一刻最像你把这座城养起来了？', 'CITY PLAY BUILDING',
         [('等到人口跨线，新一档建筑亮了', 'g'), ('收入不再摇摆，可以连续几轮排建设了', 'y')]),
        ('一座外地城从秩序差变稳定以后，你最记得税率终于不用来回改，还是城市慢慢显出你自己的样子？', 'CITY BUILDING RULES',
         [('记得税率能放着，说明这座城总算稳了', 'y'), ('记得重新建起的街区，看得见这里变了', 'a')]),
        ('给总督配过随从后再回旧档，你更想看看他的履历，还是看看他带过的城如今能做什么？', 'MAN CITY RULES',
         [('看履历，想记住这个人一路做了哪些事', 'r'), ('看城，新设施和人口更能看出一路怎么走来的', 'g')]),
    ]),
    ('重绘后还会拉近看的地方', '让玩家回想地图细节、港口和新增阵营视角。', [
        ('重制版镜头拉远看过一整圈地中海，你最记得连成一片的海岸线，还是点开地图后才看懂的城镇分布？', 'STORE MAN SEGA',
         [('记得海岸，视野拉开后很多地方都想再看', 'a'), ('记得城镇分布，叠层一下让我读懂了地图', 'p')]),
        ('看完尤利乌斯和迦太基的开场，你更想回看家族怎么介绍自己，还是多看一眼不同文明的城市？', 'INTRO CAM STORE',
         [('回看开场，换个旁白就能看到另一种立场', 's'), ('回看城市，想再看看两边造出来的样子', 'a')]),
        ('用过地图旋转后，你最喜欢从另一个角度看港湾，还是更容易找到原先被标记盖住的城市？', 'MAN SEGA STORE',
         [('看港湾，哪怕已经熟了也想转过来看看', 'a'), ('找城市，把重叠的标记分开特别顺手', 'p')]),
    ]),
    ('下一次还想试什么', '回顾版本开关、派系选择与战役节奏。', [
        ('玩过重制预设后，你接下来最想拿经典规则跑熟悉的罗马家族，还是保留商人换一个派系？', 'FAQ RULES CAM',
         [('经典配熟阵营，想看看哪些回合真的变了', 'f'), ('留商人换派系，想从新地方找交易线路', 'w')]),
        ('重新看到帝国战役选页，是点亮新的阵营让你更想回来，还是维多利亚陪玩的老开局？', 'MAN FAQ INTRO',
         [('新阵营，等了很久终于能从那个开头进图', 'c'), ('老开局，已经很熟的那段反而更想再走', 'h')]),
        ('用 2.0.5 重制版玩过学院和人口选项后，你还想复盘旧城，还是拿新规则再养一座城？', 'RULES PATCH PLAY BUILD',
         [('复盘旧城，想找出是哪一步让它长起来', 'p'), ('开新城，想看看换个安排能长成什么', 'i')]),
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
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in references.split()], 'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Windows Steam《全面战争：罗马 重制版》帝国战役和重制规则作答，题面明确提示时可比较经典开关。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.total-war-rome-remastered', '全面战争：罗马 重制版', ['steam-885970'],
    'Steam Windows 重制正式本体（2.0.5，public 8081527）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 885970，Windows 公开构建 8081527（2022-01-25）。',
           '只用本篇帝国战役；重制新增商人、代理中心、规则配置和地图改进。',
           '和 2004 年 Rome: Total War、Rome II、亚历山大及蛮族入侵的独有内容分开。'),
)]
