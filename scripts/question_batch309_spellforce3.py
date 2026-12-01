from question_authoring import SIGNALS, pack


PREFIX = 'SF3311290'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'THQ Nordic 本体商品页', 'https://store.steampowered.com/app/311290/?l=schinese', 'developer', 'SpellForce 3 Reforced 名称、原生 Windows、英雄与三族。', '只适用 App 311290。'),
    reference('BUILD', 'Steam Windows 公开版 9689656', 'https://steamdb.info/app/311290/depots/', 'store_build_history', '默认公开版与 Legacy 分支、日期和构建号。', '以公开 Reforced 分支为准。'),
    reference('RE', 'Grimlore Reforced 正式更新', 'https://steamcommunity.com/app/311290/announcements/', 'developer', '重做本体战役、天赋、基地、神器及 Journey、Arena。', '不计扩展独占的阵营、故事和关卡。'),
    reference('CTRL', 'THQ Nordic Reforced 共用界面示范', 'https://www.youtube.com/watch?v=Aeg8l2hcplI', 'developer', '02:10 建造、02:40 分派工人、02:53 神石、03:08 分区。', '只用共享游戏功能，不采用主机按键。'),
    reference('START', 'GOGJ Windows Reforced 开篇截图实录', 'https://gogj.tokyo/2022/06/21/spellforce3-reforced-playlog-1/', 'firsthand_gameplay', '诺里亚、塔哈尔、贝特朗、灰堡，预设和自建天赋、工人、教程回看。', '以 Reforced 的实玩序章为准。'),
    reference('VILLAGE', 'GOGJ Windows 实录：法洛恩村和遗迹入口', 'https://gogj.tokyo/2022/06/29/spellforce3-reforced-playlog-4/', 'firsthand_gameplay', '克拉拉、马特、伊斯格里姆的专树、遗迹门、戈尔邀约、农场。', '只取对话、人物、地图和资源界面。'),
    reference('HUB', 'GOGJ Windows 实录：穆兰迪尔后期和伙伴栏', 'https://gogj.tokyo/2022/10/23/spellforce3-reforced-playlog-13/', 'firsthand_gameplay', '安加、伊莉娅和伊安娜，四人队与永光城来信。', '人物对话及回顾，不引用战斗方法。'),
    reference('ABIL', 'GOGJ Windows 实录：天赋、属性和神石', 'https://gogj.tokyo/2022/06/16/spellforce-3-reforced-japanese-memo/', 'firsthand_gameplay', '属性、神石传送、技能点及角色面板。', '只用本篇角色界面。'),
    reference('TREES', 'GOGJ 角色天赋面板实录', 'https://gogj.tokyo/2022/06/19/spellforce-3-reforced-japanese-memo-abilities/', 'firsthand_gameplay', '元素系、白魔法、领导力和伊斯格里姆专属天赋。', '避开具体技能数值。'),
    reference('ART', 'Reforced PC 神器实玩与截图', 'https://wiki.spellforce.info/wiki/Spellforce_3:_Reforced_-_Artefacts_Locations', 'firsthand_gameplay', '穆兰迪尔工作台、旧日遗物、伊斯格里姆护甲、法师笔记、三座纪念柱、永光城。', '只用明确标为 Reforced 的记录。'),
    reference('JOURNEY', 'Journey 自建英雄、城镇和合约实玩', 'https://www.reddit.com/r/SpellForce/comments/vtorgp/spellforce_3_journey_quick_beginners_guide/', 'firsthand_gameplay', 'Heroes 自建、商店、佣兵和可选合约。', '只用 PC 共有选单和已实装内容。'),
    reference('MAP', 'Journey《往日碎片》Windows 实况', 'https://www.youtube.com/watch?v=grnG5wyupdY', 'firsthand_gameplay', '合约《往日碎片》给出早期穆兰迪尔、塑形者遗迹与钥匙目标。', '仅用于地图和回顾。'),
    reference('WORK', 'Reforced 开篇工位实测记录', 'https://steamcommunity.com/app/311290/discussions/0/3191360735166618065/', 'firsthand_gameplay', '市政厅和前哨显示分区人手、补员与分派。', '不假设工人可用资源任意购买。'),
]


SLOTS = [
    ('造出自己的塔哈尔', '通过预设、法术偏好和外观记录角色投入方式。', [
        ('序章过后，轮到你创建塔哈尔。直接用预设职业，还是亲手选三条天赋树？', 'RE START',
         [('选预设，先看看这套职业玩起来顺不顺', 't'), ('自己搭，想把喜欢的几系放到一个人身上', 'b')]),
        ('塔哈尔的发型和体格还没定。你先捏到满意，还是先把背景中的他想好再动外观？', 'START',
         [('先捏，想让他一出场就有自己的样子', 'a'), ('先想好他的性格，再选符合印象的样子', 'r')]),
        ('又能点一个天赋了。塔哈尔的领导力和元素系都有你想点的，你先投哪边？', 'START ABIL TREES',
         [('点领导力，想把他养成带队的人', 'r'), ('点元素，想试试新的法术能和哪一系搭起来', 'b')]),
    ]),
    ('关卡工位怎么分', '通过分区工位、设施与开支观察资源判断。', [
        ('序章的伐木小屋和猎人小屋都空着，先到的工人你分给哪边？', 'START CTRL WORK',
         [('先伐木，想把下一批建筑早点排上', 'q'), ('先去猎人小屋，让食物先有进账', 'y')]),
        ('法洛恩村刚解锁农场，现有食物还够。你马上腾位置建，还是等旧设施吃紧再换？', 'VILLAGE CTRL',
         [('现在建，想早点摸清新设施能供上多少', 'f'), ('等吃紧再换，先让眼下的生产照常跑', 'y')]),
        ('前哨的人手快补齐了。你想先查看各建筑的缺人提示，还是看库存跌得最快的是哪项？', 'WORK CTRL START',
         [('看空工位，想先让闲下来的建筑开起来', 'y'), ('看库存，先把最明显的缺口堵上', 'p')]),
    ]),
    ('回到据点先办什么', '区分对剧情联络、支线与探索的优先级。', [
        ('戈尔请你去巴尔加·戈尔，伊斯格里姆还在研究遗迹。接下来你想跟哪条线？', 'VILLAGE',
         [('顺着邀约找戈尔，想知道他找我有什么事', 'w'), ('先陪伊斯格里姆进遗迹，想弄懂这道门后面是什么', 'p')]),
        ('克拉拉说探索完穆兰迪尔再来找她。离开遗迹时，你想先回村，还是转进新地图？', 'VILLAGE ART',
         [('先回村，想知道她还有什么话没交代', 's'), ('先开新地图，想看看别的地方有什么', 'w')]),
        ('在穆兰迪尔收到约去永光城的匿名信。你想先赴约，还是先回埃奥尼亚之刃看看旧伙伴？', 'HUB',
         [('先去永光城，想知道写信的人是谁', 'p'), ('先去埃奥尼亚之刃，想看看旧伙伴的近况', 's')]),
    ]),
    ('从哪里追遗物', '区分拼谜、跑图与专心收齐特定藏品。', [
        ('知道世界之眼要三张法师笔记后，你会特意补最后一张，还是等主线顺路经过？', 'ART RE',
         [('专门跑一趟，想尽快打开这口箱子', 'c'), ('主线经过再找，我想先看现在这段故事', 's')]),
        ('利安农河边遇到第一座纪念柱。你想沿河找其他柱子，还是先去卡莉娅修女的难民营？', 'ART',
         [('沿河找柱子，想看看它们是不是一套', 'p'), ('先去难民营，想先了解这片地方发生过什么', 's')]),
        ('艾耶利斯誓约要不同族的信物。看到线索后，你先追某族最后一件，还是慢慢补齐各族？', 'ART',
         [('先补眼看就能拿到的那件，想离集齐更近一点', 'q'), ('各地都去看看，想顺便见识不同族的地方', 'w')]),
    ]),
    ('队里最后一个位置', '通过伙伴位、角色专属能力与装备取舍观察组队偏好。', [
        ('普通出图还有一个空位。你带继续研究遗迹的伊斯格里姆，还是换已经入队的伊安娜？', 'VILLAGE HUB RE',
         [('带伊斯格里姆，想让老搭档继续跟着塔哈尔', 'r'), ('换伊安娜，想试试她的分身玩法', 'b')]),
        ('伊莉娅还有技能点。你把已有的白魔法往深处点，还是开一个没用过的天赋分支？', 'TREES ABIL VILLAGE',
         [('先点深，想让她一路带着的那套本事更完整', 'g'), ('开另一支，想试试她还能担起什么角色', 'i')]),
        ('伊斯格里姆的套装还差几个部件。你先找齐，还是先给他换上包里的散件？', 'ART VILLAGE RE',
         [('先找齐，想替伊斯格里姆把自己的护甲拼回来', 'c'), ('先换散件，想让他沿着现在的天赋继续成长', 'b')]),
    ]),
    ('地图上多走一步', '观察玩家更想借神石看新地方、补内容还是整理任务。', [
        ('穆兰迪尔外圈能逛了，北面神石旁还有伊斯格里姆的外甲。你先去那边，还是先找工作台看缺件？', 'ART ABIL',
         [('先走北面，想一边开图一边捡回部件', 'w'), ('先看工作台，弄清还缺哪些再跑', 'p')]),
        ('两座神石都已点亮。你会传回前一处补没看的边角，还是继续沿地图向前？', 'ABIL CTRL',
         [('传回，想把先前看见却没过去的地方补上', 'c'), ('继续向前，新地方比回头更吸引我', 'w')]),
        ('第一次逛永光城时，匠人公会和城里别的区域都能去。你会从公会开始翻线索，还是先在城里问人？', 'ART HUB',
         [('先去公会，想自己翻出点线索', 'p'), ('先在城里问问，想听人怎么说这座城', 's')]),
    ]),
    ('旅程模式的准备', '观察独立英雄成长、商店和合约选择。', [
        ('Journey 刚建英雄，手头够招一位佣兵或换装备。你先办哪件？', 'RE JOURNEY',
         [('招佣兵，想先组出玩着顺手的小队', 'b'), ('换装备，想先把这个新英雄养起来', 'g')]),
        ('Journey 有《山羊贼》和《兽人与精灵》可接。你先点哪份委托？', 'JOURNEY RE',
         [('接《山羊贼》，好奇偷羊是怎么一回事', 's'), ('接《兽人与精灵》，想体验另一种规模的地图', 'i')]),
        ('Journey 跑过一张图，朋友也上线了。你想用现有英雄一起接合约，还是各开一个新角色？', 'RE JOURNEY',
         [('带现成英雄，想看看各自练出的角色怎么配', 'o'), ('各开新的，想和朋友从头试一套不同玩法', 'i')]),
    ]),
    ('从主篇换一种玩法', '通过重读教程、无尽模式和新增地图区分练习、尝鲜与复盘。', [
        ('刚第一次在序章分配工人。明白大概后，你会回菜单重看短教程，还是进下一段边做边学？', 'START CTRL',
         [('回去再看一遍，想把每个按钮记牢', 't'), ('继续往下，想看下一处有工位的地图会怎样', 'w')]),
        ('Arena 要另开角色，Journey 能把英雄留到下次。今晚你选哪种开局？', 'RE JOURNEY',
         [('开 Arena，想看白板角色这局能打出怎样的成绩', 'k'), ('开 Journey，想下次还能接着养同一个人', 'g')]),
        ('遭遇战里有张新图 Bitter Canyon。你带熟悉的阵营去看新图，还是回熟图试另一族？', 'RE STEAM BUILD',
         [('保留阵营换图，想看这次营地是什么样', 'w'), ('换阵营不换图，想单独摸清新阵营差在哪', 'f')]),
    ]),
    ('重新想起开头', '回顾开场留下的是人物背景、伙伴关系还是玩法转换。', [
        ('序章从诺里亚切到伊萨莫的孩子。后来提起开场，你更常说这层父子关系，还是塔哈尔在灰堡的处境？', 'START STEAM',
         [('父子关系，知道自己在扮演谁的孩子让我想接着看', 'r'), ('灰堡的处境，我更记得塔哈尔怎么被身边人看待', 's')]),
        ('塔哈尔在灰堡醒来，贝特朗还是他愿意说话的人。你最记得两人聊天，还是那段从序章跳到八年后的转折？', 'START',
         [('两人聊天，老朋友在那一刻显得很实在', 's'), ('八年后的转折，一下让我想弄清中间发生了什么', 'p')]),
        ('从林间小队走到贝特朗接应的营地，第一幕最抓你的是哪一段？', 'START CTRL',
         [('林子里能绕出去看一眼，捡到东西比赶剧情有意思', 'w'), ('突然能给伐木和狩猎排人，玩法一下展开了', 'y')]),
    ]),
    ('法洛恩村之后还记得什么', '回顾地方人物、古代城址与专属养成。', [
        ('塔哈尔念完咒语，遗迹门开了。你更好奇他为什么能开门，还是想看伊斯格里姆找到的古城？', 'VILLAGE',
         [('想追塔哈尔的身世，为什么这个人偏偏可以', 'r'), ('想进城看遗迹，想知道塑形者留下了什么', 'w')]),
        ('克拉拉请你帮忙，马特说话却不好听。你回想法洛恩村时，更记得谁的那段对话？', 'VILLAGE',
         [('记得克拉拉，想知道她还在为村里操心什么', 's'), ('记得马特，想回看换种说法对话会怎么走', 'i')]),
        ('伊斯格里姆终于进队，你最记得这个爱研究的矮人，还是他多出来的塑地天赋页？', 'VILLAGE TREES',
         [('记得他研究遗迹时的样子，越聊越像同行的人', 's'), ('记得天赋页，想弄明白它怎么塞进我的队伍', 'b')]),
    ]),
    ('收集时真正喜欢的事', '回顾道具成形、隐藏角落和挖掘信息的偏好。', [
        ('跑来跑去找完旧日遗物的碎片，你更记得拼完那刻，还是那些原本不会再去的地方？', 'ART RE',
         [('记得拼完，看见零零碎碎最后变成一个完整物件', 'c'), ('记得绕路，连熟悉的地方都能发现没见过的角落', 'w')]),
        ('替伊斯格里姆拼好护甲后，你更喜欢弄懂护甲的来历，还是试试成套效果？', 'ART VILLAGE',
         [('他的故事，我喜欢看队友也有不靠塔哈尔推进的事', 's'), ('成套效果，我想看同一个人换配装后能有多不一样', 'f')]),
        ('在世界之眼那条线上，你更享受认出笔记之间的联系，还是终于把永光城那口箱子打开？', 'ART',
         [('认出线索，喜欢几个地图上的东西突然接起来', 'p'), ('打开箱子，我最记得最后一样终于到手', 'c')]),
    ]),
    ('下次还会回哪个存档', '回顾模式体验是留住人物、切换视角还是练新条件。', [
        ('Journey 回到穆兰迪尔的《往日碎片》，你更在意看见较早的遗迹，还是能用自己养的角色重新逛那里？', 'MAP JOURNEY RE',
         [('看早期遗迹，想把同一个地方前后对起来', 's'), ('带自己的英雄逛，想看看会不会养出另一种玩法', 'b')]),
        ('Arena 一次结算后，你更想开同一套路追一次分数，还是改用上回没碰的法术？', 'RE',
         [('追分，想看看能不能把同样的开局做得更远', 'k'), ('换法术，想看看不熟悉的办法能跑多久', 'i')]),
        ('再进本篇晚期的穆兰迪尔时，你最想重新安排四人队，还是把永光城来信接着看完？', 'HUB RE',
         [('换四人队，想起还有伙伴没试着带过', 'b'), ('跟着信去，我对写信人和塔哈尔的关系还有兴趣', 's')]),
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
            'interpretation_boundary': '按 Windows Steam 本体 Reforced 的战役、遭遇战与免费 Journey、Arena 作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.spellforce-3-reforced', 'SpellForce 3 Reforced（咒术力量3）', ['steam-311290'],
    'Steam Windows Reforced 正式本体及免费模式（public 9689656）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 311290，2022-10-14 Windows 默认公开构建 9689656。',
           '以重制本篇、三族经济、Journey 和 Arena 为准。',
           '不采用 Legacy 原版、Soul Harvest 或 Fallen God 独占内容。'),
)]
