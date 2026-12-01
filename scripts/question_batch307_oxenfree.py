"""Oxenfree, Night School Studio's original Steam desktop edition (388880)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('OX307_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam 简中：2016 年 Oxenfree 原作',
            'https://store.steampowered.com/app/388880/?l=schinese', 'official_product',
            '原生桌面版、简体中文界面与字幕|艾利克斯、乔纳斯|对话和收音机',
            '仅初代及其免费多周目更新。'),
    _source('STUDIO', 'Night School Studio：Oxenfree 原作',
            'https://nightschoolstudio.com/oxenfree', 'official_product',
            '爱德华岛、对话系统、世界交互|角色、视觉画面、音乐和配音|开发团队短片',
            '影片和文字只取本作。'),
    _source('PRESS', 'Night School 新闻资料：初代角色与实机机制',
            'https://nightschoolstudio.com/press-kit/oxenfree-press-kit/', 'official_product',
            '林地、旧设施、异常电台|艾利克斯和乔纳斯|好友关系和追求诺娜',
            '只关心游戏中的虚构事件。'),
    _source('LANG', 'Night School：Steam 版官方简中更新',
            'https://store.steampowered.com/news/posts/?appgroupname=Oxenfree&appids=388880&enddate=1616980241&feed=steam_community_announcements',
            'official_update', '官方 2018 年 10 月加入简中全程文本|初代 PC',
            '目前 Steam 标题仍为 Oxenfree。'),
    _source('CN', '原版 Steam 中文实录：奥森弗里',
            'https://www.bilibili.com/video/BV1gt411Z7Wz/', 'localization_reference',
            '奥森弗里用名|中文 PC 实机|开场角色',
            '作为通用译名和初期实际画面的对照。'),
    _source('CNALT', '中文 PC 原生实录：狼奔豕突 / 奥森弗里',
            'https://www.youtube.com/watch?v=Mz6AI6eeiYg', 'firsthand_gameplay_reference',
            '两种中文社区用名|PC 全流程出场、同行和对话氛围',
            '题面中文地点为辨识性描述。'),
    _source('PLUS', '开发团队发布：初代 Steam 免费 New Game+',
            'https://store.steampowered.com/news/posts/?appids=388880&enddate=1465596315', 'official_update',
            '免费第二轮|新增对白、地点和结局',
            '只问重玩过本作的体验。'),
    _source('PLAY', '初代完整实玩与多人关系节点',
            'https://playerassist.com/oxenfree-walkthrough/', 'firsthand_gameplay_reference',
            '渡船合影和码头告一段落|收音机、电话、现场分路|庄园船坞、幻灯片、末段合影',
            '只用同版可交叉验证的剧情与操作选项。'),
    _source('CHOICES', '初代实玩三种路线的对话选择',
            'https://www.fuzionbyte.com/oxenfree-100-walkthrough/', 'firsthand_gameplay_reference',
            '篝火、接电话、调停争论、选同行人、船坞和录音机|不选择对话可沉默',
            '只取不同版本一致的剧情和选择，不使用主机控制指示。'),
    _source('STEAMGUIDE', 'Steam 初代实玩：收集、静默及结尾变化',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=797888762', 'firsthand_gameplay_reference',
            '异常信号、阿德勒信件|静默与关系结局|迈克尔和乔纳斯|二周目差异',
            '只取与 Steam 更新一致的结尾。'),
    _source('LETTERS', '2016 年同版原作收集录像',
            'https://www.youtube.com/watch?v=Rjvp0tK2M2g', 'firsthand_gameplay_reference',
            '主街、观景崖、海滩、营地和塔下|异常收听和阿德勒信件',
            '只用这些地标和游戏藏品。'),
    _source('AUDIO', 'PC 实玩评测：边走边聊和静音选择',
            'https://time.com/4178013/review-oxenfree-wrestles-with-teenage-distress-and-devastation/',
            'firsthand_gameplay_reference', '对话气泡会淡去|可以沉默、插话|音画风格与电台',
            '不直接复述评论措辞。'),
    _source('GDC', 'GDC 叙事实玩报告：初代角色和结尾',
            'https://media.gdcvault.com/gdc2017/GameNarrativeReview/KeltieWright%20Narrative%20Review_Oxenfree.pdf',
            'firsthand_gameplay_reference', '开场合影|海滩、米尔纳、阿德勒庄园|关系和尾声',
            '结局的具体角色变化按自己的存档判断。'),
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
            'source_ids': ['OX307_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '以初代按自己那次上岛的经历作答，没遇到这个情境就换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'oxenfreepc307', '奥森弗里（Oxenfree）', ['steam-388880'],
    'Night School Studio 2016 年 Steam 初代，官方支持简中，常见别称《狼奔豕突》。',
    [
        _slot(1, '要不要接这句话', '比较主动介入、缓和和把话留给当事人。', [
            ('渡船同行开始闲聊', '渡船上，乔纳斯刚加入你和伦的话题。艾利克斯头上已冒出回答，你会怎么做？', 'PC CN PLAY AUDIO',
             [('选一句接上，让乔纳斯也聊进来', 'r'), ('不点气泡，先听两个人说下去', 'p')]),
            ('篝火上克拉丽莎问伦', '篝火游戏里，克拉丽莎问伦是不是喜欢诺娜。你想怎么接话？', 'PRESS PLAY CHOICES',
             [('帮伦把话题带过去', 'r'), ('向大家挑明他其实喜欢诺娜', 'g'), ('让回答淡掉，等伦自己说', 'p')]),
            ('重聚后伦和乔纳斯争论', '在塔上重聚时，伦和乔纳斯吵起来。你会怎么接？', 'CHOICES CNALT',
             [('劝两人先别怪谁', 'r'), ('提醒乔纳斯别把过错全推给伦', 'g'),
              ('先听完，让对话气泡自己淡掉', 'p')]),
        ]),
        _slot(2, '谁先陪谁', '观察听完邀约、队伍同行安排与即时判断。', [
            ('主街码头单独聊', '刚上岛，乔纳斯想单独跟你说几句，伦准备往前走。你选什么？', 'CN PLAY CHOICES',
             [('和乔纳斯单独聊一会儿', 'r'), ('谢绝，继续跟伦走', 'g')]),
            ('电话另一条线', '塔里跟伦通话时，克拉丽莎打进另一条线。你会怎么接？', 'PLAY CHOICES',
             [('先跟伦把现在的话说完', 'r'), ('先切过去听克拉丽莎那边怎么了', 'p')]),
            ('三人可同行去主街', '重聚之后要去主街找东西，你会叫谁同行？', 'CHOICES PLAY',
             [('叫乔纳斯，和刚认识的继兄多聊聊', 'r'), ('叫诺娜，听听她一路上碰到什么', 's'),
              ('叫伦，和熟朋友一起去', 'h')]),
        ]),
        _slot(3, '在异常旁多停一会儿', '比较深入查收音机线索、听背景和追当下目标。', [
            ('去找伦路上的林地异常', '去找伦的树林里，岔到低处能看到一块异常石头。你要绕下去吗？', 'PLAY LETTERS',
             [('下去用收音机听听是什么', 'w'), ('先沿原路去找伦', 'g')]),
            ('第一次在石堆边听见噪声', '海滩边，收音机刚在石堆旁发出杂音。你会怎么继续听？', 'STUDIO CHOICES PLAY',
             [('把旋钮放慢，从有杂音的一段细找', 'p'), ('先放下收音机，看看洞里有什么变化', 'w')]),
            ('米尔纳外面的异常石头', '米尔纳前哨，靶子旁有处异常，另一边是克拉丽莎的方向。你先走哪边？', 'PLAY LETTERS',
             [('先去靶子边把那段信号听了', 'c'), ('先继续找克拉丽莎', 'r')]),
        ]),
        _slot(4, '这次绕路值不值', '区分搜集、同伴优先和地方探索。', [
            ('观景崖两样收集', '拿到新收音机后回到观景崖，附近既有异常，也有阿德勒信件。你先做哪件？', 'PLAY LETTERS',
             [('先找地上的信，看看她留下什么', 's'), ('先听这里的异常广播', 'w')]),
            ('主街礼品店附近', '刚在岛上主街换了收音机，店旁还有能顺路找的信，你怎么走？', 'PLAY CHOICES LETTERS',
             [('先找一下店旁的阿德勒信件', 'c'), ('先往阿德勒庄园方向走', 'g')]),
            ('营地可返回的信', '游戏后半段可以再坐缆车去营地找信，也能直接赴下一处集合。怎么选？', 'PLAY LETTERS',
             [('坐缆车折回，看看营地还落了什么', 'c'), ('直接去下一处和朋友会合', 'r')]),
        ]),
        _slot(5, '碰到循环时', '观察用声音、空间变化和他人对话寻找方向。', [
            ('营地反复出现帐篷', '你走了几遍又回到营地，帐篷边多了台录音机。你先试哪件事？', 'CHOICES PLAY',
             [('停下来听这台录音机能播出什么', 'p'), ('沿路再走一遍，看看还有什么变了', 'w')]),
            ('桥边诺娜与录音机', '桥边，诺娜坐在几台录音机旁边。你先跟她说话，还是先看录音机？', 'PLAY CHOICES',
             [('坐过去，先听诺娜说完', 'r'), ('先把几台录音机处理好，继续找出路', 'g')]),
            ('中继站的伦与两台录音机', '中继站里伦又走开了，附近出现了录音机。你会先做什么？', 'CHOICES PLAY',
             [('跟着伦，看看他往哪边走', 'r'), ('停下来看看这次出现的录音机', 'p')]),
        ]),
        _slot(6, '快进故事还是逗留一会', '观察推进目标、听当地故事与照顾同行人的取舍。', [
            ('阿德勒庄园船坞可谈伦', '在阿德勒庄园，诺娜就在船坞，你也还没查完屋子。你先忙哪边？', 'PLAY CHOICES',
             [('去船坞听她怎么想伦的事', 'r'), ('先回屋里查该找的东西', 'g')]),
            ('岛上的游客收听点', '上岛后经过游客导览点，同伴还在往海滩走。你会怎么做？', 'PRESS PLAY',
             [('先停下来听一段关于岛的介绍', 's'), ('先跟人去海滩，回头再听', 'r')]),
            ('乔纳斯提出听录音', '后段进了避难所，乔纳斯请你用那台录音机。你怎么做？', 'CHOICES PLAY',
             [('先停下来，按他说的把录音放出来', 'r'), ('继续走，先看看前面还有什么', 'g')]),
        ]),
        _slot(7, '把眼前的事排个顺序', '比较按人物、先弄清来龙去脉或追看下一幕。', [
            ('电话挂断后先找谁', '塔里挂了电话，伦在树林，克拉丽莎在米尔纳。你先去谁那里？', 'PLAY CHOICES GDC',
             [('先走林地那边，去见熟悉的伦', 'r'), ('先去米尔纳，看克拉丽莎那边怎么样', 'g')]),
            ('庄园进屋前的码头', '到阿德勒庄园，大家在码头讨论小船。你会留着听，还是往屋门走？', 'PLAY GDC',
             [('先等大家把小船的事说完', 'r'), ('先往屋门走，看看里面有什么', 'w')]),
            ('集体拍照前的闲话', '避难所外要拍合照，伦就在边上，还能过去说几句。你先做什么？', 'PLAY CHOICES',
             [('先听伦怎么说他和诺娜的事', 'r'), ('先跟大家把这张合照拍了', 'a')]),
        ]),
        _slot(8, '一句话会把关系带到哪', '观察玩家对角色关系中直说、留白或换话题的取舍。', [
            ('篝火之后去问伦的事', '篝火游戏散场，诺娜还坐在毯子上。你会绕过去跟她聊伦吗？', 'PLAY CHOICES',
             [('去跟诺娜聊几句，问问她怎么想', 'r'), ('先不提这事，直接去找乔纳斯', 'g')]),
            ('陌生的诺娜想要距离', '在去中继站的路上碰见诺娜，她让你别靠近。你会怎么做？', 'PLAY CHOICES',
             [('在原地停下，让她说完', 'r'), ('朝她那边走，试着讲清发生了什么', 'g')]),
            ('迈克尔问要不要离开本地', '最后一次回忆里，迈克尔问要不要去外地上学。你会怎么劝他？', 'CHOICES STEAMGUIDE',
             [('建议他出去试试', 'w'), ('希望他留在本地', 'r')]),
        ]),
        _slot(9, '同一张岛的声音', '比较声音、风景和具体发现带来的印象。', [
            ('洞里的杂音与裂口', '想起第一次进洞，最容易让你想起那一刻的是哪个细节？', 'STUDIO PRESS GDC',
             [('收音机突然不对劲的声音', 'a'), ('两人面对一个陌生裂口的反应', 's')]),
            ('主街与森林两种气氛', '走了一圈爱德华岛，你更愿意停下来感受哪处的气氛？', 'PC STUDIO CNALT',
             [('主街店面和路灯旁', 'a'), ('进了树林，只看见前面的小路', 'h')]),
            ('庄园屋里的两种记忆载体', '阿德勒庄园里，哪样东西最让你觉得岛上确实有人长期住过？', 'PLAY CHOICES GDC',
             [('地下室的幻灯片和放映机', 'a'), ('阿德勒留在岛上的那些信', 's')]),
        ]),
        _slot(10, '为什么记得那张照片', '观察玩家从场面、伙伴或前后变化记住画面的理由。', [
            ('渡船的第一张照片', '伦在渡船上叫大家合照，你回想起来最喜欢那张照片哪一点？', 'CN PLAY GDC',
             [('那时船上三个人才刚认识齐', 'r'), ('它把上岛前的夜色留住了', 'a')]),
            ('避难所门边的合影', '避难所门口那张合照，你最在意它留下了什么？', 'PLAY CHOICES',
             [('大家绕了那么久终于又站在一起', 'r'), ('门口的几个人像是给这一晚留个记号', 's')]),
            ('结尾的照片和旁白', '回想结尾说起每个人后来怎样时，你更留意什么？', 'GDC STEAMGUIDE',
             [('艾利克斯说起大家时的语气', 's'), ('照片里还有哪些人站在一起', 'r')]),
        ]),
        _slot(11, '关系留下了什么', '了解回顾时注意亲近、独立与共同的地方。', [
            ('艾利克斯和新继兄', '玩完后再想艾利克斯和乔纳斯，你更关心哪种变化？', 'PC LANG CNALT STEAMGUIDE',
             [('他们能不能真把对方当家人', 'r'), ('他们后来能不能把自己的想法讲清楚', 's')]),
            ('伦和诺娜的关系', '说到伦和诺娜，你记得自己在哪种时候最想帮他们？', 'PRESS PLAY CHOICES',
             [('在篝火旁，最想帮伦把尴尬话题接过去', 'r'), ('在塔里分人时，最想留他们独处一会', 'y')]),
            ('迈克尔和克拉丽莎的旧日', '玩过迈克尔和克拉丽莎在场的海边回忆，你更想弄明白哪部分？', 'STEAMGUIDE GDC',
             [('他们当时怎么相处', 'r'), ('过去的谈话怎样改变了当晚的艾利克斯', 's')]),
        ]),
        _slot(12, '下一轮想改什么', '观察重玩动机来自变换对话、补线索还是看不同走向。', [
            ('从头重玩试冷场', '熟悉了渡船和篝火上的话题，再上岛你最想试着改什么？', 'AUDIO PLAY STEAMGUIDE',
             [('比上次多接几次话，看看伙伴怎样反应', 'r'), ('好几次都保持沉默，听大家自己聊下去', 'p')]),
            ('回游补异常或信', '再走一回爱德华岛，路上你最想补什么？', 'LETTERS STEAMGUIDE',
             [('错过的阿德勒信件，弄清她的经历', 'c'), ('以前没停下来听的异常广播', 'w')]),
            ('二周目的改动', '玩过初代免费二周目，你最想再比较哪部分和第一次有什么不同？', 'PLUS STEAMGUIDE',
             [('艾利克斯在熟悉地方多说了哪些话', 's'), ('沿活动范围走走，找以前没见过的场面', 'w')]),
        ]),
    ],
)]
