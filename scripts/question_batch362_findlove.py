"""Sunseeker Games original Find Love or Die Trying on Windows, app 1714320."""

from question_authoring import pack, source, three_situations


STORE = 'https://store.steampowered.com/app/1714320/Find_Love_or_Die_Trying/?l=schinese'
DEV = 'https://sunseekergames.itch.io/find-love-or-die-trying'
CN_RUN = 'https://www.bilibili.com/list/ml2766176947?bvid=BV1LY4y1s7sw&oid=639995765'
ENDING = 'https://www.youtube.com/watch?v=8I-DuuqapRs'
EARLY = 'https://www.youtube.com/watch?v=x7WePA1D4uI'

SOURCES = [
    source('FLOT_WIN', 'Sunseeker Games Steam Windows · 寻爱或赴死', STORE, 'official_store',
           '2021 本体、简中，独立于续篇，玩家可选角色性别、单人、故事分支。'),
    source('FLOT_STUDIO', 'Sunseeker Games 本体 · Kat 和节目阵容', DEV, 'developer',
           '岛上节目主持 Kat，Allie 的运动、科学家 Scarlett、家族公司的 Violet、游戏玩家 Terra、青梅竹马 Yui。'),
    source('FLOT_OPEN', 'Sunseeker Games 正式本体 PC 预告', 'https://www.youtube.com/watch?v=0fzDsAhwreU',
           'developer', '岛上真人秀、认识角色、节目与气氛，以及手绘美术。'),
    source('FLOT_CN', '中文 Windows 初代实玩 · 综艺、前后对话和八结局', CN_RUN, 'firsthand_gameplay_reference',
           '开头与再录、Terra、Yui、Violet、Allie、Scarlett、Kat 和各自结尾、是否信任 Kat。',
           '只取当事人对话和阅读选项，不引原文或涉及现实伤害的内容。'),
    source('FLOT_EARLY', 'PC 本体实玩 · 再一轮节目遇见 Yui、Terra 和 Allie', EARLY, 'firsthand_gameplay_reference',
           '重复进入节目时能看不同搭档的认识顺序，保留具体场景不把每个选择都解释为新结局。'),
    source('FLOT_MID', 'PC 本体实玩 · Violet 的过去及节目转折',
           'https://steamcommunity.com/sharedfiles/filedetails/?id=2607823477', 'firsthand_gameplay_reference',
           'Violet 的家族背景逐步进入节目故事，可以对照先入印象。'),
    source('FLOT_END', 'PC 本体实玩 · 时间线后段及各角色结局', ENDING, 'firsthand_gameplay_reference',
           '可选择信任 Kat，结束阶段分角色结尾，能保存和重读。只需要玩家已实际读过。'),
    source('FLOT_ORDER', 'Steam Windows 本体亲玩 · 节目路线讨论',
           'https://steamcommunity.com/app/1714320/discussions/0/3191359938378778748/', 'firsthand_gameplay_reference',
           '大部分早期人物选择影响所见场景与顺序，最终关系选项另见本体录像。'),
    source('FLOT_AFTER', 'Sunseeker Games Steam · 生死相约单独应用',
           'https://store.steampowered.com/app/3329650/?l=schinese', 'official_store',
           '同系列追加独立商品。只用来区分范围，不移入场景。'),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ('Kat 开场时先关注什么', '区分进入节目时认角色、搞懂规则及由自己进入故事。', (
        ('第一次听 Kat 介绍岛上的节目。介绍和镜头刚过，你会先留意参赛的人，还是看这档节目到底怎么安排？',
         '先看人，几个初次见面的人都想听他们说说自己|先留意安排，准备知道是什么节目再选跟谁说话', 'r p', 'FLOT_STUDIO FLOT_OPEN FLOT_CN'),
        ('新档能自己设置主角。你会先选一个用得顺的名字就进节目，还是想一想什么身份更适合这次故事？',
         '直接开始，岛上谁先碰见我比较想知道|想过再选，这回希望读起来像自己想演的那个人', 'w r', 'FLOT_WIN FLOT_CN'),
        ('已经听过一次 Kat 的节目开场。重开时你愿意先把她的介绍重听一遍，还是继续到第一次能选搭档的地方？',
         '重听介绍，知道后面以后会注意她当时说的细节|继续到搭档那里，今天想多看一位先前错过的人', 's w', 'FLOT_OPEN FLOT_CN FLOT_ORDER'),
    )),
    ('节目录制先认识谁', '真实的节目交谈选择，少用抽象缩写和情节标签。', (
        ('这一次岛上能先见运动员 Allie 或游戏迷 Terra。你愿意先看 Allie 的提议，还是先跟 Terra 待一段？',
         '找 Allie，想看她在节目里会先带来什么变化|找 Terra，想听看起来最不按节目套路走的人说话', 'w r', 'FLOT_STUDIO FLOT_EARLY FLOT_CN'),
        ('节目这轮遇到 Violet 和 Scarlett。你先去看 Violet 回应被安排好的见面，还是想看看科学家 Scarlett？',
         '先看 Violet，想知道她在镜头前和私底下差多少|先看 Scarlett，她说的东西最出乎我意料', 's i', 'FLOT_STUDIO FLOT_MID FLOT_ORDER'),
        ('第二遍播出时，Yui 和另一个参赛者都见过了。你会先补和 Yui 当时没看过的见面，还是换一位去认识？',
         '补 Yui，第一轮里她和主角的旧事还没听清|换一位，想知道重来后还会看见什么新场景', 's w', 'FLOT_EARLY FLOT_CN FLOT_ORDER'),
    )),
    ('面对几个想继续看的片段', '前段真人秀分支不夸大为多个结局，用装置中的可读选择。', (
        ('Terra 开始聊游戏时，你会让这次约会顺着她的话读下去，还是留个档，之后再去看另一场？',
         '先和 Terra 读下去，想看她把聊游戏的劲带到节目里的样子|留档试别场，今天想在两种约会之间比一比', 'r f', 'FLOT_STUDIO FLOT_EARLY FLOT_END'),
        ('刚读完 Allie 那段，节目会安排下一场。你是先把今天见到的谈话看完，还是把空出的时间用来读另一位？',
         '接着看今天的，和她相处的过程还没过瘾|去看另一位，想知道在同一轮节目里别人怎么看这些事', 's w', 'FLOT_STUDIO FLOT_EARLY FLOT_ORDER'),
        ('开场已经见过 Scarlett，这次能去看她的新约会。你会马上去，还是先把另一位的对话读完再回来？',
         '去看 Scarlett，想知道她会准备什么不一样的东西|先读完另一位，已经开始的这段更想接着读', 'i q', 'FLOT_STUDIO FLOT_CN FLOT_ORDER'),
    )),
    ('主持人和选手的说法怎么听', '围绕节目台前台后变化写实际读取取舍。', (
        ('Kat 介绍的节目和你后来看到的不一样。你会先回想开场她是怎么说的，还是继续读她接下来透露的事？',
         '回想开场，想看看哪些话已经提示过现在的事|继续读，最想知道她下一步会对主角说什么', 'p s', 'FLOT_OPEN FLOT_END FLOT_CN'),
        ('节目读到 Violet 家族真正有关系的那段。你想先接下去看她怎么回应，还是先停一下想她早先说过什么？',
         '接着看，想看她这时候愿意多说什么|停一下，想把同一个人在前后的几段关系连起来', 'r p', 'FLOT_MID FLOT_CN'),
        ('读过 Yui 和主角以前的相处后，马上回到录制。你会继续跟着镜头，还是回去补一次这段旧事？',
         '继续跟拍，想看旧事对今天会造成什么变化|回去补读，想听清 Yui 说老朋友时的样子', 'q s', 'FLOT_EARLY FLOT_CN'),
    )),
    ('连续几轮节目中这一轮看什么', '用本体确实存在的再录或同一场重读选择。', (
        ('节目重新回到相似的开始。你会选前一轮刚好没见上的 Terra，还是选熟人，看看这回哪里不一样？',
         '选 Terra，想补一个原来没看到的人|选熟人，和上回相同的地方更容易看出这轮变了什么', 'w f', 'FLOT_EARLY FLOT_ORDER'),
        ('又走到 Allie 的其中一次约会。你会沿熟悉的路线继续，还是把这次有限的时间留给没有读过的约会？',
         '留在 Allie 那边，重新看到同一幕我觉得放松|换去未读的，不想再错过上一轮没见到的内容', 'h w', 'FLOT_EARLY FLOT_CN'),
        ('已经读过节目再来一轮后，想重开这个存档。你会从早先保留的选择开始，还是回开场再看看 Kat？',
         '从存档读，这次只想比一下别的参赛者的反应|回开场，知道有下一轮之后想把最初的介绍看清', 'f p', 'FLOT_CN FLOT_END FLOT_ORDER'),
    )),
    ('这一晚把结尾留给谁', '末段有角色分流，基于人物和画面而不是测哪条结局正确。', (
        ('最后能选跟谁走时，你会跟读起来一直很熟的 Yui，还是先看一路让你意外的 Violet 会去哪里？',
         '选 Yui，想把这段很早就有的关系看完|选 Violet，知道她的过去之后更想看接下来', 'r s', 'FLOT_CN FLOT_END'),
        ('到最后选择的人里有 Terra 和 Allie。哪一位的结局让你愿意放在自己这轮的最后看？',
         'Terra，最好奇那个爱玩游戏的家伙以后会是什么样|Allie，想看一起在岛上走了这么久之后她会往哪去', 'r w', 'FLOT_END FLOT_EARLY'),
        ('结尾前已经看了 Scarlett 和 Kat 的来路。你会先选 Scarlett 的收尾，还是在这轮跟着 Kat 看最后一幕？',
         '选 Scarlett，想知道她离开节目之后会忙什么|选 Kat，从主持到幕后，她的整段变化想一起看完', 'r s', 'FLOT_STUDIO FLOT_END FLOT_CN'),
    )),
    ('信任 Kat 那段怎么玩', '只写虚构对话和是否回读，去掉实际伤害选项。', (
        ('读到后面游戏问你能否信任 Kat。你会当场顺着她把这段读完，还是先保存，回去看她第一次怎么介绍节目？',
         '当场相信，想看看她这次把原先没提到的话怎么说完|先留档回看，看看前后的说法自己能不能放在一起', 's p', 'FLOT_END FLOT_OPEN FLOT_CN'),
        ('Kat 从主持人的口吻转成讲自己的事。你会先让她讲完，还是停在这段，把原来几次出现过的她想一遍？',
         '让她讲完，想先听人把自己的话说好|停下来想，对照前后才能弄明白她为什么在这里', 'o p', 'FLOT_CN FLOT_END'),
        ('如果第一次读到了 Kat 的结尾，再打开你想重温主持人的开场，还是把别的参赛者在最后的情况读一遍？',
         '重温开场，知道后来发生的事以后她第一句话又有意思|读别人的结尾，想看同一段之后其他人是什么样', 's w', 'FLOT_OPEN FLOT_CN FLOT_END'),
    )),
    ('重玩时先看另一个角色还是另一轮', '细分补充一幕、角色选择与节目开头。', (
        ('已经看了 Yui 的结局。再打开原版，你会先补 Scarlett 的一场对话，还是去结尾选另外一人？',
         '补 Scarlett 的对话，前面还没怎么认识她|去看另一结尾，想和记得的 Yui 那一幕对照', 'r c', 'FLOT_STUDIO FLOT_CN FLOT_END'),
        ('上次完整读了 Violet 在中间公开的过去。新的一轮你想再读前后对比，还是去 Terra 那边看没见过的场景？',
         '再读 Violet，想看看第一次以为无关的一段是否有意思|去 Terra 那边，今晚比较想开一段新约会', 'p w', 'FLOT_MID FLOT_EARLY FLOT_CN'),
        ('Allie 和 Terra 的结尾都看过。你今晚更想再看节目录制的部分，还是把结尾停在还没看过的人那里？',
         '重看录制，认识同一群人之后他们的话听着会不一样|看新结局，自己玩过的几条还想拼得更完整', 's c', 'FLOT_OPEN FLOT_END'),
    )),
    ('岛上的人留下什么印象', '用原作明确角色设定与转折回顾。', (
        ('想起岛上的 Terra，你先记得她说起玩游戏时的劲，还是想起一开始觉得不搭的节目到后来也有她的故事？',
         '记得她聊游戏，认识这人就是从这点开始的|记得后来的故事，没想到我会在节目里见到她那一面', 'r s', 'FLOT_STUDIO FLOT_EARLY FLOT_END'),
        ('读过 Allie 的结局后，你更多想起她第一次带来的不安分，还是那时候周围的人跟着改变了说话的方式？',
         '想到她的样子，前面一出现就能认得|想到其他人，节目本来那种规规矩矩的感觉突然变了', 'r o', 'FLOT_STUDIO FLOT_EARLY FLOT_END'),
        ('想到 Violet，你更容易记住第一次见她的画面，还是知道她的家族以后才听明白的一次对话？',
         '记住初见，刚出场时整个人的样子很抢眼|记住后来的对话，旧印象到那一段才真正改了', 'a p', 'FLOT_STUDIO FLOT_MID'),
    )),
    ('记得哪次节目自己的变化', '从现场节目与读者的观察留下一些区分。', (
        ('这一档节目中，开场认识的 Kat 和后来见到的 Kat 不太一样。你最记得台前的语气，还是后面她讲到自己的事？',
         '台前语气，一听就知道自己又进到这次录制了|讲自己的事，知道背后还有一段故事以后才真正记住她', 'a s', 'FLOT_OPEN FLOT_END FLOT_CN'),
        ('节目重新开始的时候，你更喜欢拿同一个人比较两回见面，还是喜欢换人以后完全不知道接下来是哪一段？',
         '喜欢比较，熟悉的画面像是可以看出一点新东西|喜欢换人，节目里第一次见到一段故事最有趣', 'f w', 'FLOT_EARLY FLOT_ORDER'),
        ('读到 Yui 与主角认识已久时，你更喜欢这一段像普通的旧朋友相处，还是节目本身逐渐让这件事变复杂？',
         '喜欢两人说话，放在什么节目里都想继续听|喜欢事情变复杂，原先觉得熟悉的关系后来要再想', 'h p', 'FLOT_STUDIO FLOT_EARLY FLOT_CN'),
    )),
    ('同一张图和同一句话', '观察原创画面与叙述节奏的实际吸引力。', (
        ('说起移动到岛上别墅后的画面，你会想起几个角色站在一起的样子，还是先听到 Kat 说开始时的感觉？',
         '想起大家站在一起，一开始从画面就能分出谁不一样|想到 Kat，节目一开始的口吻比画面更容易让我认出它', 'a r', 'FLOT_OPEN FLOT_CN'),
        ('第一次见 Scarlett 时，你更记得科学家出场的形象，还是她很快让一次常规约会变得不按预期？',
         '记得出场，她那种样子比我预先想得鲜明|记得出乎意料，碰到她之后更不知道下一次节目会怎样', 'a i', 'FLOT_STUDIO FLOT_CN'),
        ('本篇岛上原声听过以后，你更想回去看出背景音乐在哪些片段变了，还是直接重读最喜欢的那位的结局？',
         '想仔细听原声，后面有一段跟开场听着很不同|想重读角色结局，主要还记得那里人物经历的事', 'a s', 'FLOT_WIN FLOT_END'),
    )),
    ('什么让你愿意读完几种结局', '用本体多结局体验辨别收集、理解与个人兴趣。', (
        ('读了一些结尾后，你更想把其他人也看一遍，还是只想回最喜欢的那条把前面没留意的部分读清？',
         '把其他人也看一遍，想知道同一轮节目还能有多不同|补喜欢的那一条，已经知道自己愿意为谁重读', 'c r', 'FLOT_END FLOT_CN'),
        ('看过 Kat 的决定和之后的结尾，你更想弄清她知道这节目哪些事，还是再看一次别人离开岛的样子？',
         '想弄清她知道什么，从先前几次对话里能听出变化|想看别人后来怎样，认识这么多人以后最惦记他们', 'p s', 'FLOT_END FLOT_CN'),
        ('本篇最后能选别人以后，你还有兴趣先把岛上前几天一遍遍读，还是先把没见过的结尾逐个看过？',
         '重读前几天，知道真正的情况后再看开场最有趣|补其余结局，希望每个人到最后都能真的看完', 'p c', 'FLOT_ORDER FLOT_END FLOT_CN'),
    )),
]


PACKS = [pack(
    'findloveordietryingpc', '寻爱或赴死', ['steam-1714320'],
    'Sunseeker Games 2021 Steam Windows 独立本体，题材为虚构岛上节目的选择与人物叙事。',
    [three_situations(number, topic, purpose, *variants)
     for number, (topic, purpose, variants) in enumerate(SCENES, 1)],
    notes=(
        '前期遇到不同人多数改变可读的互动，不视作一定改变结局。按本人已有体验择题。',
        '无后续《生死相约》、Fan Pack 的附加资料、直接复刻对话或不适宜的情节操作。',
    ),
)]
PACKS[0]['sources'] = SOURCES
