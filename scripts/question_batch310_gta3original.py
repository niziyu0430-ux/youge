"""Grand Theft Auto III, the original 2002 Windows release distributed on Steam (12100)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('GTA310_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('STEAM', 'Steam 支持：Grand Theft Auto III 旧版',
            'https://help.steampowered.com/en/wizard/HelpWithGameTechnicalIssue?appid=12100', 'official_product',
            '2002 年 5 月 Windows 原版|Steam app 12100|原版手册链接', '与后来的最终版区分。'),
    _source('PC', 'Take-Two 与 Rockstar 的 2002 年电脑原版公告',
            'https://ir.take2games.com/static-files/8f1a3e16-66c5-42ec-9f8f-9b63311149bd', 'official_product',
            '电脑原版发售|自定义外观和 MP3 电台|回放和两种控制方案|开放城市',
            '只取原版正式电脑功能。'),
    _source('MANUAL', 'Steam 收录的 2002 电脑版官方手册',
            'https://store.steampowered.com/manual/12100/', 'official_product',
            '三城区|附带地图|交通、车载电台、配乐和存档说明',
            '地点按虚构城市和附图写，玩法只用无害体验。'),
    _source('MAP', 'Rockstar 客服：原版游戏内只有小雷达',
            'https://support.rockstargames.com/articles/1fFkT735dys8pMIwvk3Q74/lack-of-in-game-map-in-gta-iii',
            'official_product', '原版 PC/Mac 不带全岛菜单地图|可从支持页参考三地区地图',
            '正常开放的地图和公开地标。'),
    _source('DISPLAY', 'Rockstar 客服：PC 原版显示选项',
            'https://support.rockstargames.com/articles/2ZIuo0cE1Ac6vqzkh0srl6/slow-performance-issues-in-gta-iii',
            'official_product', '选项菜单、字幕、绘制距离、帧率限制',
            '只问设置偏好，不给环境安装步骤。'),
    _source('TRAIL', 'Rockstar 客服：PC 画面残影',
            'https://support.rockstargames.com/articles/2dTrvLX92f8NnTpmH5h0i/gta-iii-appearing-blurry-on-pc',
            'official_product', '打开或关闭 Trails 残影选项', '只问原版设置。'),
    _source('REPLAY', 'Rockstar 客服：保存和查看原版回放',
            'https://support.rockstargames.com/articles/2nuT1xITuiSf4HZDQI5ELx/saving-replays-in-gta-iii',
            'official_product', '可回看刚玩过的画面、存下回放、绕车查看',
            '只用游戏里的风景回放。'),
    _source('DEV', 'Dan Houser 与 Leslie Benzies 的电脑版访谈',
            'https://www.gamespot.com/articles/grand-theft-auto-iii-qanda/1100-2862089/', 'developer_interview',
            '原版电脑回放记录最后约 30 秒|可调视距和音效|游戏镜头',
            '用无害的普通漫游画面。'),
    _source('REGIONS', 'Rockstar 原版手册的三岛附图',
            'https://media-rockstargames-com.akamaized.net/rockstargames-newsite/img/manuals/en_us/GTATrilogy_GTAIII_PS2_Manual_M01.pdf#page=8',
            'official_product', '波特兰、斯汤顿和海岸之谷地标|大桥、机场、住区、广播台',
            '此版手册只交叉核实地图；PC 的功能以上列电脑手册为准。'),
    _source('PLAY', '2002 电脑版实玩图录',
            'https://gamefaqs.gamespot.com/pc/548931-grand-theft-auto-iii/faqs/17747',
            'firsthand_gameplay_reference', '收藏数和环境地点|三城区各处公共地标|收音机和存档',
            '只用正常地图区域、藏品和可选择菜单。'),
    _source('VIDEO', '2002 Windows 原版流程实录',
            'https://www.youtube.com/watch?v=bZMyBAjQ-QE', 'firsthand_gameplay_reference',
            '波特兰开场、经典雷达、车上电台|斯汤顿与海岸之谷的过场',
            '剧情题使用人物、转场与视觉体验。'),
    _source('CAST', 'Rockstar 原版十周年角色回顾',
            'https://media.rockstargames.com/broadcast/20111020/en_US_web.html', 'official_product',
            'Claude、8-Ball、Salvatore、Misty、Donald Love 等正式角色名',
            '只用于原版人物。'),
    _source('WALK', 'Steam 玩家原版实玩与三个住处',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=141968413', 'firsthand_gameplay_reference',
            '早期住处|斯汤顿的公寓与桥|海岸之谷正常开放|原版收藏',
            '只用正常漫游选项。'),
    _source('RADIO', '电脑原版 Chatterbox FM 收听实录',
            'https://www.youtube.com/watch?v=3lPytfSy-04', 'firsthand_gameplay_reference',
            'Lazlow 谈话节目和虚构广告', '引用节目事实，不复述对白。'),
    _source('STATS', '玩家的原版 PC 游戏 Stats 截图',
            'https://www.grandtheftwiki.com/File:Stats-GTAIII-PC.jpg', 'firsthand_gameplay_reference',
            '原版暂停菜单统计和藏品进度', '只问玩家怎么看进度。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['GTA310_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按 2002 年原版电脑游戏里的体验作答，没玩过该处可换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'gta3originalpc310', '侠盗猎车手3（原版）', ['steam-12100'],
    'Rockstar 2002 年 Windows 原版 Grand Theft Auto III，原 Steam AppID 12100。俗称 GTA3。',
    [
        _slot(1, '到了一区先看哪里', '比较偏爱街巷、城市建筑或视野开阔的地方。', [
            ('波特兰唐人街和港口', '刚能自由逛波特兰，你想先看唐人街的店面，还是去港口逛逛？', 'MANUAL REGIONS VIDEO',
             [('先去唐人街看招牌和街口', 'a'), ('先去港口看看岸边', 'w')]),
            ('斯汤顿公园和校园', '斯汤顿岛刚开放，你想先逛贝尔维尔公园，还是去自由城校园那边？', 'REGIONS PLAY',
             [('先去公园，走一圈绿地', 'h'), ('先看看校园和附近的大楼', 'w')]),
            ('海岸之谷的机场与住区', '到了海岸之谷，你先看弗朗西斯机场，还是先去雪松林住区？', 'MANUAL REGIONS PLAY',
             [('去机场附近看一大片开阔地', 'w'), ('去有院子和坡道的住区逛', 'h')]),
        ]),
        _slot(2, '车里留哪个台', '比较街头音乐、节目对话与自己的选曲。', [
            ('谈话台与歌剧台', '在自由城闲逛，车载电台切到谈话台和歌剧台时，你会留下哪一个？', 'PC MANUAL RADIO',
             [('Chatterbox，听主持人接听众电话', 'r'), ('Double Cleff FM，听歌剧和老唱腔', 'a')]),
            ('流行台和快节奏电台', '准备从波特兰港区回街上时，你更想听 Lips 106 还是 Rise FM？', 'MANUAL VIDEO',
             [('留在 Lips 106 听流行歌', 'h'), ('换 Rise FM，跟着快一点的电子节奏', 'i')]),
            ('自选 MP3 还是游戏撰写的节目', '原版 PC 能听自选 MP3。今天逛自由城，你用自选台还是原有电台？', 'STEAM PC MANUAL',
             [('换到 MP3 台，听自己挑过的歌', 'a'), ('留在游戏电台，听台里的节目和广告', 's')]),
        ]),
        _slot(3, '认路靠什么', '区分地图预览、辨识方向与逐步熟悉街区。', [
            ('波特兰用随附地图或雷达', '波特兰的小雷达只能看附近。第一次找港口，你靠什么认路？', 'MAP MANUAL REGIONS',
             [('打开随游戏附的自由城地图', 'p'), ('跟着小雷达，再看眼前的街口', 'w')]),
            ('斯汤顿地图记街口', '刚逛斯汤顿，看到公园和自由城校园，你更愿意记哪种路标？', 'MAP REGIONS PLAY',
             [('记公园跟校园的大致位置', 'p'), ('一条路走两次，记下街角长什么样', 't')]),
            ('机场一带迷路', '在海岸之谷绕回机场附近，你想先看附图弄清朝向，还是顺着机场外面的路看看？', 'MAP REGIONS',
             [('先对照地图，找自己在岛上哪一角', 'p'), ('再走一小段，看道路通到哪儿', 'w')]),
        ]),
        _slot(4, '走同一趟还是换条路', '观察玩家在已开放区域来回时如何改变行程。', [
            ('波特兰沿地面或坐高架车', '波特兰车站已经能用了，你会坐一段高架列车，还是沿原来的街道继续逛？', 'MANUAL REGIONS VIDEO',
             [('坐一站，换个高度看这片街', 'a'), ('沿街走，随时能停下看看', 'w')]),
            ('两地常规路线已解锁', '斯汤顿开通后，回波特兰你更想走卡拉汉桥，还是坐地铁？', 'MANUAL WALK',
             [('走桥，看看两边的海岸', 'a'), ('坐地铁，顺便看看车站', 'w')]),
            ('海岸区不带标记的选择', '海岸之谷机场已经逛过，你会再走一段沿岸的路，还是去看已开通的升降桥？', 'REGIONS WALK',
             [('沿岸再走走，记住住区和海的距离', 'w'), ('去看升降桥，认一认回城的路', 'p')]),
        ]),
        _slot(5, '这一小段要不要存', '比较留存风景、从别的角度看与继续游玩。', [
            ('卡拉汉桥景色的短回放', '刚才路过卡拉汉桥的天色挺喜欢，你会用 PC 版回放再看一遍吗？', 'PC REPLAY DEV',
             [('打开短回放，换个角度再看', 'a'), ('接着逛，把注意力放在下一段路', 'w')]),
            ('波特兰住处有空存档', '刚办完一段剧情，波特兰的住处就在附近，你要先存档吗？', 'MANUAL VIDEO WALK',
             [('回住处存下这段进度', 'y'), ('先继续逛，下次路过再存', 'w')]),
            ('在新城区多留一个档', '海岸之谷的住处能存档了，你会另开一个位置，还是继续用原来的档位？', 'STEAM MANUAL WALK',
             [('另留一份，想回旧城区时好找', 'y'), ('沿用一份，打开就是最新进度', 'g')]),
        ]),
        _slot(6, '画面与声音怎么调', '观察偏好清楚的界面、沉浸感还是稳定性。', [
            ('霓虹灯的 Trails', '波特兰晚上的画面有残影，你会在显示选项里把 Trails 关掉吗？', 'DISPLAY TRAIL',
             [('关掉，夜里也想看清楚', 'p'), ('留着，灯光拖出的一层感觉挺好', 'a')]),
            ('斯汤顿天际线的视距', '斯汤顿远处的楼不太清楚，显示菜单里可调视距。你会怎么选？', 'DISPLAY DEV',
             [('拉长一点，想看清远处的轮廓', 'a'), ('保留较短视距，先保画面顺畅', 'y')]),
            ('人物对白的字幕', '第一次见到唐纳德·洛夫，听过场时你会开字幕吗？', 'DISPLAY VIDEO CAST',
             [('打开字幕，怕落下一句', 'p'), ('听角色声音，注意他的表情和语气', 'a')]),
        ]),
        _slot(7, '继续逛还是看一眼进度', '观察游戏藏品、当前目的地与回看统计的排序。', [
            ('唐人街角落的藏品', '刚在波特兰捡到一个隐藏包裹，你会再看看附近，还是先办眼前的事？', 'PLAY WALK',
             [('在附近再找一个', 'c'), ('先跟着雷达去下一处', 'g')]),
            ('机场与派克溪之间', '机场那边已经找过藏品，派克溪还没逛过。接下来你想到哪？', 'REGIONS PLAY',
             [('再扫一扫机场附近没看的地方', 'c'), ('换去派克溪看看街区长什么样', 'w')]),
            ('统计里的隐藏包裹', '暂停前你还想确认自由城藏品进度。你会现在看统计，还是等逛完这段再看？', 'STATS PLAY',
             [('现在打开 Stats 看还差多少', 'p'), ('先继续沿街找，回头再核进度', 'c')]),
        ]),
        _slot(8, '原版 PC 还能做点什么', '区分保留游戏呈现、调整个人设置和留下一段回忆。', [
            ('外观选单与原来的夹克', '重玩原版 PC，外观菜单能换样子。你会保留克劳德的夹克还是试试另一套？', 'STEAM PC MANUAL',
             [('留着原来的夹克', 'h'), ('挑另一种喜欢的外观', 'a')]),
            ('听车声或把配乐调大', '自由城一路上既有街声也有电台，你打开音量设置想突出哪一边？', 'MANUAL DEV RADIO',
             [('把电台调得比街声清楚', 'a'), ('把街声留响一些，听周围在发生什么', 'w')]),
            ('保存回放与现在看一遍', '刚在斯汤顿绕完公园，PC 的短回放能保存。你会把这一段留住吗？', 'DEV PC REPLAY',
             [('存下回放，想重看时还有', 'c'), ('现在回看一次，转身接着逛', 'w')]),
        ]),
        _slot(9, '开场过场留下什么', '比较对角色的关注和对城市转场的记忆。', [
            ('断桥开场的第一印象', '开场抵达波特兰时，你更记得卡拉汉桥的画面，还是身边的 8-Ball？', 'CAST VIDEO',
             [('记得大桥在城市上方的样子', 'a'), ('记得克劳德和 8-Ball 第一次同行', 'r')]),
            ('米丝蒂去车库', '过场里米丝蒂到了乔伊的车库，你更留意人物说话，还是车库本身？', 'CAST VIDEO WALK',
             [('人物见面时说话的感觉', 'r'), ('车库、汽车和这个街区的样子', 'a')]),
            ('阿苏卡在斯汤顿的公寓', '换到斯汤顿后第一次到阿苏卡的公寓，你更记得地方变了，还是面孔变了？', 'VIDEO WALK',
             [('记得新的楼和窗外的城区', 'w'), ('记得玛丽亚和阿苏卡出现的关系', 's')]),
        ]),
        _slot(10, '哪个声音一听就认得', '比较游戏电台、城市声音和故事声线。', [
            ('原版加载与寻呼提示', '想起自由城旧版，你先想到开场音乐，还是原版寻呼机的提示音？', 'MANUAL VIDEO',
             [('开场音乐，听到就知道进了哪一作', 'a'), ('寻呼机音，常听它响起才知道有新事', 'g')]),
            ('Lazlow 连线还是虚构广告', 'Chatterbox 的节目里，你最记得的是主持人在电话里的反应，还是夹在中间的广告？', 'RADIO MANUAL',
             [('主持人和来电人接话的样子', 'r'), ('那些听起来一本正经的虚构广告', 'i')]),
            ('车上电台与下车后', '自由城的声音里，你更记得车里传出的歌，还是下车后四周的街声？', 'PC DEV MANUAL',
             [('车里的歌，总跟某段路绑定', 'a'), ('两边脚步和车声，像在逛一条活街', 'w')]),
        ]),
        _slot(11, '哪一片城市让你停得久', '比较留意城市结构、公共地点与自由活动。', [
            ('波特兰清晨和斯汤顿傍晚', '你更想重看波特兰天亮的工业街，还是斯汤顿天快黑时的高楼？', 'REGIONS VIDEO PC',
             [('波特兰，想看空街慢慢热闹起来', 'h'), ('斯汤顿，想看楼的影子和灯', 'a')]),
            ('自由地走过公园和机场', '不赶故事时，你更愿意去斯汤顿公园绕一圈，还是去机场外看它有多大？', 'PLAY REGIONS',
             [('回公园走一圈熟路', 'h'), ('看看机场和周围能通到哪里', 'w')]),
            ('老版实际可以记住的东西', '没有全城菜单地图的原版，你最喜欢靠哪种记忆慢慢认熟自由城？', 'MAP MANUAL',
             [('一眼认出的桥和大楼', 'p'), ('一段段实际走过的小街', 't')]),
        ]),
        _slot(12, '哪种原因让你重开原版', '了解重玩故事、漫游听歌和收集的缘由。', [
            ('回到开局的进城感觉', '再玩旧版，你会从克劳德刚到波特兰开始，还是载入能看三片城区的存档？', 'STEAM PC VIDEO WALK',
             [('从头看这座城怎么一点点打开', 's'), ('载入旧档，先去上次最喜欢的地方', 'w')]),
            ('斯汤顿重逛与藏品', '重返斯汤顿一天，你更想补漏掉的包裹，还是随便听一会儿车载电台？', 'PLAY MANUAL',
             [('补没收齐的隐藏包裹', 'c'), ('切个喜欢的台，再逛一圈', 'a')]),
            ('保留老画面或重看进度', '把原来那份存档重新打开，你最想先看旧城画面，还是看看以前玩到了多少？', 'PC REPLAY STATS',
             [('回到熟街，看看原版的光线和颜色', 'a'), ('打开统计，看看当时还留了什么没做', 'p')]),
        ]),
    ],
)]
