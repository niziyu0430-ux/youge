from question_authoring import SIGNALS, pack


PREFIX = 'LBL2215200'
PLAY = 'https://gamefaqs.gamespot.com/ps5/554067-lego-batman-legacy-of-the-dark-knight/faqs/82608/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'TT Games Steam Windows 简体商品说明', 'https://store.steampowered.com/app/2215200/LEGO_Batman_Legacy_of_the_Dark_Knight/?l=schinese', 'developer', '2026-05-22、简中名、故事及本地双人、标准版和豪华版的差异。', '题包用 TT Games 这款独立作品的标准版。'),
    reference('ZH', '同一 Steam 商品的繁体名称', 'https://store.steampowered.com/app/2215200/LEGO_Batman_El_Legado_del_Caballero_Oscuro/?l=tchinese', 'developer', '同一 App 繁中名 LEGO 蝙蝠俠：黑暗騎士傳奇。', '简中界面另见标准商品页。'),
    reference('BUILD', 'Steam Windows public 26442335', 'https://steamdb.info/app/2215200/depots/', 'store_build_history', '2026-11-11 默认构建，Windows 本体 depot 2215201。', '构建号不代表版本公开说明。'),
    reference('FAQ', '华纳 LEGO 游戏正式 FAQ', 'https://legogamessupport.wbgames.com/hc/en-us/articles/43979623023123-LEGO-Batman-Legacy-of-the-Dark-Knight-FAQ', 'developer', '7 位本体角色、哥谭地点、战车、套装、蝙蝠洞、同屏双人。', '小丑和哈莉的可玩篇属于暴行收藏。'),
    reference('LAUNCH', '华纳 TT Games 正式本体发售与搭档说明', 'https://press.wbd.com/us/media-release/warner-bros-games-tt-games-dc-and-lego-group-launch-legor-batmantm-legacy-dark-knight', 'developer', '夜翼、吉姆·戈登、蝙蝠女、猫女及其游戏内独有装置，蝙蝠洞扩建。', '以标准版发布的内容为限。'),
    reference('BATCAVE', 'TT Games 蝙蝠洞官方开发日志', 'https://www.youtube.com/watch?v=gXD7WquBKrI', 'developer', '服装衣柜、蝙蝠车、战利品摆放和洞内功能。', '只用不用实体积木码也可体验的项目。'),
    reference('DC', 'DC 同作品人物与起源故事', 'https://www.dc.com/games/lego-batman-legacy-of-the-dark-knight-2026', 'developer', '青年布鲁斯、影子联盟、哥谭和陆续加入的伙伴。', '限定新作的乐高故事。'),
    reference('UPDATE', '华纳 10 月正式 PC 更新公告', 'https://legogamessupport.wbgames.com/hc/en-us/articles/56348113528211-LEGO-Batman-Legacy-of-the-Dark-Knight-October-15-2026-Update', 'developer', 'Steam/Epic PC 的正式维护范围。', '11 月仅有构建记录，题面不依赖新增机制。'),
    reference('PC', 'Windows 正式版全流程分段实机', 'https://www.youtube.com/watch?v=Vcnw7Fbpu68', 'firsthand_gameplay', '华纳标准战役、庄园、训练、蝙蝠洞、冰山会所、猫女、北极世界、植物园、博物馆等。', '只核关卡经历与虚构玩法。'),
    reference('PARTNER', 'Windows 11 实测的搭档小装置', 'https://www.pcgamer.com/games/action/lego-batman-legacy-of-the-dark-knight-review/', 'firsthand_gameplay', '猫咪进入小通道、蝙蝠女无人机空中抓点、本地分屏。', '取测试者在 Windows 亲自体验的游戏交互。'),
    reference('CNCUT', '简中实机分段与场景用名', 'https://www.bilibili.com/video/BV17SLP6JEtB/', 'firsthand_gameplay', '韦恩庄园、史莱克百货商店、北极世界、韦恩快车等同作章节。', '实机选取标准版正篇。'),
    reference('MENU', '本作地图、角色、车辆和暂停菜单实测', PLAY + 'menus', 'firsthand_gameplay', '标路点、支线显示、可选搭档、红积木外观、照片、回听对白。', '同作界面，PC 与主机按键不同。'),
    reference('CITY', '本作哥谭地图的实测内容', PLAY + 'gotham-city-exploration', 'firsthand_gameplay', '电台地图提示、竞速、穿行试炼、谜题、动物园动物和韦恩快车。', '不采战斗流程或现实行动。'),
    reference('SKILL', '本作技能积木与工作台双系统实测', PLAY + 'skills-gadgets-and-upgrades', 'firsthand_gameplay', '技能积木用在技能页、韦恩科技芯片用在工作台；侦测、吸附积木粒、收藏侦测。', '区分两种资源，题面限探索和能力配法。'),
    reference('MIMES', '史莱克百货商店与蝙蝠洞挑战板实测', PLAY + 'mission-6-mimes', 'firsthand_gameplay', '猫女、百货店猫头、游戏机迷宫、猫咪红砖、初代游戏造型与挑战展板。', '猫咪迷宫是关卡里的乐高游戏机。'),
    reference('IND', '韦恩工业和韦恩快车实测', PLAY + 'wayne-industries', 'firsthand_gameplay', '电脑分析玩具熊、韦恩快车、城市往返。', '谜题保持在游戏界面内。'),
    reference('CHAL', '蝙蝠洞挑战壁画实测', PLAY + 'challenges', 'firsthand_gameplay', '分项挑战完成后可领取，壁画逐步补齐。', '不当作通关强制目标。'),
    reference('REPLAY', '正篇奖杯、谜题、洞内扩建和重播实测', 'https://www.powerpyx.com/lego-batman-legacy-of-the-dark-knight-trophy-guide-roadmap/', 'firsthand_gameplay', '蝙蝠电脑重打、迪斯科球、橡皮鸭、博物馆飞船、雪球以及本体物件。', '不采用 DLC 页的独占项目。'),
    reference('CACHEPC', '正篇与自由探索芯片和载具实机', 'https://www.youtube.com/watch?v=Wy9Bt9aohkU', 'firsthand_gameplay', '任务与开放区域的韦恩科技箱、奖励造型和车辆。', '同一 2026 TT Games 单品。'),
]


SLOTS = [
    ('进哥谭后第一站', '在真实城市目标和自由走动之间挑一件。', [
        ('蝙蝠车已经能开上街了。下一站在哥谭另一头，你想开车顺路逛，还是从屋顶滑翔过去？', 'FAQ LAUNCH CITY',
         [('开车，想在街上看一看来时没留意的店面', 'w'), ('滑过去，想自己找一条顺手的屋顶路线', 'i')]),
        ('地图上有一处已经开通的韦恩快车站。你会直接传过去，还是照自己下的标记一路过去？', 'IND MENU CITY',
         [('坐快车，想尽快去做那边已经排好的事', 'q'), ('照标记自己过去，喜欢沿路发现意外的东西', 'w')]),
        ('打开哥谭地图后，解谜图标和下一段主线都在眼前。你先给谜题下标记，还是直奔主线？', 'MENU CITY FAQ',
         [('标谜题，看到个没试过的谜面就想停一下', 'p'), ('直奔主线，想接着看这章两个人的故事', 's')]),
    ]),
    ('搭档的本事先试哪个', '围绕已加入的具体搭档和可交互物件。', [
        ('史莱克百货里，猫女和蝙蝠侠同行。你会停下来试她的小猫能去哪里，还是先找当前要去的楼层？', 'LAUNCH PC MIMES PARTNER',
         [('试试小猫，一上手就想看看它能钻进什么地方', 'i'), ('先上楼，这段我想顺着百货店剧情玩下去', 's')]),
        ('蝙蝠女加入后，地图上还有一座没点亮的电台。你会带她跑一趟，还是接着做原本在追的任务？', 'LAUNCH CITY PC',
         [('先点电台，这区还有什么想一次看明白', 'y'), ('接着做任务，手上这件做到一半不想换方向', 'q')]),
        ('和罗宾跑完一段剧情后，你可以先试他那套移动用的拉索，也能直接去下一个标记。你想怎么走？', 'FAQ LAUNCH PC',
         [('试拉索，换了搭档就想看看走法有什么变化', 'i'), ('去下一个标记，真遇到用得上的地方再试', 'q')]),
    ]),
    ('蝙蝠洞这一趟做什么', '让展示、切换和功能布局各有独立情境。', [
        ('蝙蝠洞的展示位置空了一块。你先摆一个刚带回的战利品，还是先去工作台看新升级？', 'BATCAVE REPLAY SKILL',
         [('先摆出来，回来能看见自己刚跑过的那一关', 'a'), ('去工作台，想知道芯片够换哪种用途', 'b')]),
        ('洞里的衣柜已经多了几套衣服。你会为现在这辆蝙蝠车重新搭一套，还是穿着默认那身开出去？', 'BATCAVE FAQ MENU',
         [('重搭一套，想让车和衣服看着像同一个时代', 'a'), ('沿用默认，我一直把那套当成这个蝙蝠侠', 'r')]),
        ('蝙蝠洞能买展示区，也能继续往科学区攒。你这次先买展示区，还是把积木粒都留着？', 'BATCAVE REPLAY FAQ',
         [('先开展示区，手边已经有几样很想摆出来', 'a'), ('留到科学区，想按自己的顺序扩建下去', 'y')]),
    ]),
    ('积木和芯片怎么花', '区分两套成长资源，保留同一轮内的真选择。', [
        ('技能积木只够点一项。扩大侦测范围和更远吸附积木粒都能选，你会先点哪个？', 'SKILL MENU',
         [('扩大侦测，想在路上多注意到可交互的东西', 'p'), ('积木粒吸远一点，路过时不用每一颗都绕回去', 'y')]),
        ('芯片刚好够给一个人升级。你在工作台先看最常用的蝙蝠侠，还是留给你刚解锁的搭档？', 'SKILL LAUNCH CACHEPC',
         [('先看蝙蝠侠，想把天天都用的东西先弄顺手', 'b'), ('攒给搭档，想多摸摸新角色能干什么', 'i')]),
        ('技能页刚升出新一档，又能点出靠近收藏品时的提示。你会点提示方便找东西，还是把这一块留给原本想点的技能？', 'SKILL MENU',
         [('点提示，之前几处明明路过还是漏掉了', 'c'), ('留给原计划，先把自己最常用的那一组点好', 'b')]),
    ]),
    ('地图支线哪一个先做', '在同一个哥谭区内选择不同的小活动。', [
        ('哥谭地图上，一个爪印指向走丢的动物，旁边还有个没开的韦恩科技箱。你先去哪一个？', 'CITY CACHEPC FAQ',
         [('去爪印，想知道动物园里哪只跑到了这儿', 'o'), ('去科技箱，正好想看看这处机关怎么开', 'p')]),
        ('这一趟得在开车计时和高处穿行试炼里选一个。你想开蝙蝠车过圈，还是自己翻屋顶？', 'CITY MENU FAQ',
         [('开车，想顺一遍一连串弯道和光圈', 't'), ('翻屋顶，每次过圈都想找个顺手的走法', 'i')]),
        ('街区的电台已经开了，地图露出了谜语人的问号和挑战路线。你还剩一会儿，先去哪个？', 'CITY PC FAQ',
         [('去问号，想弄清这个谜面藏了什么答案', 'p'), ('去挑战路线，下次还能回来把用时刷短', 't')]),
    ]),
    ('关卡要不要专程回来', '用三种实际关卡收藏追问首通、复玩和外观。', [
        ('蝙蝠电脑能重开冰山会所。你漏了迪斯科球，也刚读到下一案。今天先补球，还是先看新案件？', 'REPLAY PC MENU',
         [('重开会所，想让球凑齐后能在蝙蝠洞摆出来', 'c'), ('先看新案，收集可以等知道整条故事再回来', 's')]),
        ('在史莱克百货商店碰到电视里的小猫迷宫。你会现在解出那块红积木，还是先顺着猫女和蝙蝠侠这段看下去？', 'PC MIMES CNCUT',
         [('先玩迷宫，小猫在屏幕里走格子挺招人想试', 'p'), ('先顺剧情走，我更想知道这两个人接下来怎么相处', 's')]),
        ('北极世界结算显示还漏了一只橡皮鸭。你会重打一遍专门找它，还是转去哥谭找谜题？', 'PC REPLAY CITY',
         [('重打，这组橡皮鸭差一个就想凑齐', 'c'), ('上街找谜题，今天更想看点没走过的地方', 'w')]),
    ]),
    ('有闲空时怎么看这座城', '实际在照片、对白和本地双人场景安排自己的节奏。', [
        ('滑翔到哥谭植物园上空时，花房和夜景都入镜。你会先开照片模式拍一张，还是落下去看看里面？', 'MENU FAQ CNCUT',
         [('停下来拍，我想找个能看清花房轮廓的角度', 'a'), ('先落下去，这时更想知道里面能找到什么', 'w')]),
        ('本地双人时，朋友加入来当搭档。你们会接着走当前的故事，还是先开车绕一圈等彼此熟悉角色？', 'STEAM FAQ CITY',
         [('接着走故事，想一起看眼前这场戏怎么接', 's'), ('先逛逛，边走边试两个人怎么玩得顺', 'o')]),
        ('阿尔弗雷德刚说完一段话，你有两句没听清。你会在暂停菜单回听对白，还是先到地标再继续？', 'MENU BATCAVE PC',
         [('先回听，想把这段对话里的来龙去脉听明白', 's'), ('先过去，边走边看比较合我胃口', 'w')]),
    ]),
    ('手边成果先处理哪个', '用壁画、调色与街区收集分别考察结算偏好。', [
        ('蝙蝠洞通知有已完成挑战可领，壁画又能补一块。你会先回去领，还是继续留在街上做下一件？', 'CHAL BATCAVE CITY',
         [('现在回去领，想看这块补上后长什么样', 'f'), ('留在街上，趁这区刚逛顺接着做', 'q')]),
        ('刚收了一块能改颜色的红积木。你会打开角色页给载具试色，还是保持现在的配色先开出去？', 'MENU REPLAY BATCAVE',
         [('现在试色，想看看这辆车用新颜色是什么样', 'a'), ('保持原样，我更想开去之前没到的街区', 'w')]),
        ('开过一个芯片箱之后，附近还露出另一个箱子和街区战利品。你先去找芯片，还是先补蝙蝠洞缺的收藏？', 'CITY CACHEPC REPLAY',
         [('找芯片，工作台上还有一个改装想试', 'b'), ('补收藏，想把这区那一套战利品摆完整', 'c')]),
    ]),
    ('布鲁斯的哪一步最难忘', '回顾起源、回家与第一批伙伴的真实章节。', [
        ('回想开局，你更记得小布鲁斯在韦恩庄园的那段，还是青年布鲁斯在影子联盟学本事的那几幕？', 'DC PC CNCUT',
         [('韦恩庄园，认识布鲁斯之前先看见了这个孩子', 's'), ('影子联盟，喜欢看他从什么都不熟到渐渐上手', 'g')]),
        ('布鲁斯回家后和阿尔弗雷德开始弄蝙蝠洞。你更记得两人重新碰面的感觉，还是第一次看见洞里慢慢有了东西？', 'BATCAVE DC PC',
         [('重新见面，阿尔弗雷德一出场就有回到家的感觉', 'o'), ('洞里有了东西，后来每次回来都能看见多改了哪儿', 'y')]),
        ('冰山会所那段让蝙蝠侠和戈登搭档。你印象更深的是两人你一句我一句的反差，还是同一场景要轮着用两个人？', 'LAUNCH PC REPLAY',
         [('更记得两人讲话，一本正经和乐高的样子摆在一起很逗', 'a'), ('更记得轮着玩，一个人办不了的事另一个能接上', 'o')]),
    ]),
    ('搭档换上来后记住了什么', '不同搭档的情节或独有交互触发回顾。', [
        ('和猫女第一次进史莱克百货商店，你更记得她跟蝙蝠侠刚搭上话的样子，还是小猫能跑进自己去不了的角落？', 'MIMES LAUNCH PC',
         [('刚搭上话的时候，主要想看两人会不会真的合得来', 's'), ('小猫那段，换个小家伙以后整个场景都不一样了', 'i')]),
        ('玩过蝙蝠女的无人机以后，你更记得能在空中多一个抓点，还是她加入队伍时多了个新面孔？', 'LAUNCH FAQ PC PARTNER',
         [('多一个空中抓点，我喜欢用不一样的工具改路线', 'i'), ('多了个新面孔，故事里这伙人终于越来越齐', 'o')]),
        ('夜翼和蝙蝠女都能加入阵容之后，你更喜欢看老搭档换了身份回来，还是开始试另一套乐高装置？', 'DC LAUNCH PC',
         [('老搭档回来，我等的是看他和布鲁斯再合作', 's'), ('新装置，一换人就想摸清这套能玩什么', 'i')]),
    ]),
    ('乐高把哥谭变成了什么样', '用三个实际场所回顾玩具化细节或谜题趣味。', [
        ('走过北极世界后，你更记得企鹅展区的乐高布景，还是特地回头凑齐关卡里那组橡皮鸭？', 'PC CNCUT REPLAY',
         [('企鹅展区，那地方一看就像能搭出来的玩具场景', 'a'), ('橡皮鸭，关卡过了以后我还会想哪儿少一只', 'c')]),
        ('去过哥谭博物馆的人，回想时更惦记展厅摆出来的乐高场景，还是关卡里那几件要找的小飞船？', 'PC REPLAY FAQ',
         [('展厅，一眼看见它的样子就想放慢一点', 'a'), ('小飞船，凑一组的过程中才仔细逛了展厅', 'c')]),
        ('在暗夜里逛哥谭时，你更记得哥谭植物园用积木拼出来的样子，还是一次开车穿城时街上亮起来的招牌？', 'FAQ PC CNCUT',
         [('植物园，玻璃房和巨型乐高植物让我记得住', 'a'), ('街上招牌，车开过一条条路才觉得这城有生活', 'w')]),
    ]),
    ('什么会让你再打一次', '回顾重播、反复挑战与蝙蝠洞直观变化。', [
        ('在蝙蝠电脑上重播过一案以后，你更满足于补到漏掉的红积木，还是回去重看喜欢的那段乐高演出？', 'REPLAY BATCAVE PC',
         [('补红积木，结算少一格时我一直惦记那一格', 'c'), ('重看演出，后来还会想起台词和两个人的表情', 's')]),
        ('计时路线重来过几回，你更记得第一次通过的路线，还是终于把最好用时压下去的那一跑？', 'CITY FAQ',
         [('第一次跑通，沿途哪里要掉头到现在还有印象', 'w'), ('用时更短那一跑，前面几次练的节奏都用上了', 't')]),
        ('在洞里摆过几个任务战利品后，你更记得打开空展示区时的样子，还是逛到其中一个物件就想起当时那关？', 'BATCAVE REPLAY',
         [('空展示区，脑子里马上会想这一片以后怎么布置', 'a'), ('看到某个摆件，那一关几个人经历了什么一下就回来了', 's')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        key = 'primary' if index == 0 else f'alt-{index}'
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 2026 年 Steam Windows《乐高蝙蝠侠：黑暗骑士之遗》标准版经历作答。未开放或没玩过就换题。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.lego-batman-legacy-of-the-dark-knight', '乐高蝙蝠侠：黑暗骑士之遗', ['steam-2215200'],
    'TT Games 2026 Steam Windows 原生标准版（public 26442335）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('使用官方简中商品名，官方繁中同一 App 名为《LEGO 蝙蝠俠：黑暗騎士傳奇》。',
           '按标准版剧情与当章搭档、分屏、本地旅行、战利品、芯片、技能积木和蝙蝠洞功能出题。',
           '暴行收藏及其他付费包、实体积木兑换物件或前作专有玩法均不作为适用条件。'),
)]
