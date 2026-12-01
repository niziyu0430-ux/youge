"""Fatal Frame II: Crimson Butterfly REMAKE, 2026 Steam edition (3920610)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('FF303_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam：零 ～红蝶～ REMAKE Windows 本体',
            'https://store.steampowered.com/app/3920610/FATAL_FRAME_II_Crimson_Butterfly_REMAKE/?l=schinese',
            'official_product', '2026 年 Steam 完全重制版|简体中文|皆神村和射影机',
            '仅标准本体与公开修正。'),
    _source('WORLD', '光荣特库摩简中官网：天仓澪、茧和皆神村',
            'https://www.gamecity.com.tw/zero/crimson-re/sch/', 'official_product',
            '2003 原作与 2026 重制的区分|澪与茧关系|在废村与红蝶相遇',
            '故事事实保留官方译名，非具体危险情节。'),
    _source('WII', '任天堂原作回顾：2012 年 Wii 版',
            'https://www.nintendo.co.jp/wii/sl2j/new/index.html', 'official_product',
            '2003 原版|2012 Wii《零 ～真红之蝶～》为另一次改编',
            '仅用于核定版本，不采用 Wii 专属玩法。'),
    _source('SYSTEM', '光荣特库摩简中：牵手、新地图、支线与三种探索滤镜',
            'https://www.gamecity.com.tw/zero/crimson-re/sch/system/', 'official_gameplay',
            '牵手、阴冢、锳火堂|树月与千岁的过去|电影画面、新结局及天野月乐曲',
            '聚焦游戏虚构滤镜与剧情。'),
    _source('MOVE', '官方简中手册：探索、牵手、手电筒和道具',
            'https://www.gamecity.ne.jp/manual/zero/crimson-re/chs/4200.html', 'official_gameplay',
            '牵手恢复体力和灵力|手电筒可照亮道具|万叶丸及护身符条件',
            '题干明确手电筒可用与茧在场。'),
    _source('STEAM', '官方简中手册：Steam 键盘鼠标',
            'https://www.gamecity.ne.jp/manual/zero/crimson-re/chs/2500.html', 'official_gameplay',
            'Steam PC 能牵手、查地图、控制镜头和手电筒|支持对焦及变焦',
            '用功能名称，不要求按默认键。'),
    _source('PHOTO', '官方简中手册：浮游灵、地缚灵和双胞胎人偶',
            'https://www.gamecity.ne.jp/manual/zero/crimson-re/chs/4300.html', 'official_gameplay',
            '浮游灵照片姓名、曝光地缚灵|同框双人偶|灵视红蝶找另一具',
            '拍摄对象均为虚构。'),
    _source('SAVE', '官方简中手册：蝴蝶灯笼存档与点数兑换',
            'https://www.gamecity.ne.jp/manual/zero/crimson-re/chs/4400.html', 'official_gameplay',
            '蝴蝶灯笼可存档|点数兑换护身符或拍照模式物品|更换服装',
            '限定场景内灯笼仍亮、没有灵体。'),
    _source('MENU', '官方简中手册：整理照片、地图和拍照模式',
            'https://www.gamecity.ne.jp/manual/zero/crimson-re/chs/4500.html', 'official_gameplay',
            '照片存储并锁定|地图目标、道具和存档点|资料、拍照外框与贴纸',
            '区分截图功能与射影机探查。'),
    _source('LENS', '官方简中手册：射影机念珠与滤镜',
            'https://www.gamecity.ne.jp/manual/zero/crimson-re/chs/5300.html', 'official_gameplay',
            '念珠和空珠|焦点点数、手动对焦|灵视残影、曝光唤回与照射净血',
            '只用正常功能选择、超自然谜题和可留存资源。'),
    _source('POST', '官方简中手册：继承存档、选择章节及支线',
            'https://www.gamecity.ne.jp/manual/zero/crimson-re/chs/3200.html', 'official_gameplay',
            '通关后继承或选章、能重置指定支线|碎掉的灵石和新结局',
            '部分结局还有 NIGHTMARE 条件；题面不揭示具体达成路线。'),
    _source('TITLE', '官方简中手册：新档难度、读取与设置',
            'https://www.gamecity.ne.jp/manual/zero/crimson-re/chs/3100.html', 'official_gameplay',
            'STORY、NORMAL、BATTLE、NIGHTMARE|手动读取与自动继续|长按／切换与音画设置',
            '不用 Switch 2 专属陀螺功能。'),
    _source('UPDATE', '光荣特库摩更新：Steam Ver.1.04.00',
            'https://www.gamecity.ne.jp/zero/crimson-re/jp/update/', 'official_release_notes',
            '第四章关键道具和支线进展修正|灵石奖励和存档修复',
            '用公开修订后的条件和同版手册。'),
    _source('SIDE', 'Steam PC 实玩：十六个故事和具体地点',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=3726383754', 'firsthand_gameplay_reference',
            '逢坂家照片与日记|真壁笔记、立花千岁、老树和桐生家支线',
            '仅当天可进入的旧建筑、笔记、留影和人物过去。'),
    _source('MAP', '同版实玩：双胞胎人偶的章节与地点',
            'https://gamefaqs.gamespot.com/ps5/559199-fatal-frame-ii-crimson-butterfly-remake/faqs/82481/twin-dolls',
            'firsthand_gameplay_reference', '逢坂至立花通路|黑泽家院内|桐生家坛前等人偶地点',
            '不使用主机按键，仅同一重制版场景。'),
    _source('ROUTE', '2026 年版实玩：各章探索和剧情节点',
            'https://www.youtube.com/watch?v=LlJFn7APUXw', 'firsthand_gameplay_reference',
            '逢坂家相机及前段|桐生家放映室记录照片|立花家树月房重逢和阴冢',
            '按实录章序编写。'),
    _source('FILM', '第六章实玩：桐生家两卷影片与放映机',
            'https://intoindiegames.com/walkthroughs/fatal-frame-ii-remake-walkthrough-chapter-6-the-remaining/',
            'firsthand_gameplay_reference', '放映室的影片 1 号与放映机内的 8 号|皆神村桥的记录照片',
            '只取可选的片段顺序和影片线索。'),
    _source('CN', 'Steam 简中实玩：真壁清次郎和立花家支线',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=3685157888', 'firsthand_gameplay_reference',
            '民俗学家笔记|黑泽家书架、立花家纸门房、天之桥和阴冢|中文地点名',
            '只用在游戏中可直接核验的文书地点。'),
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
            'source_ids': ['FF303_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按已开启的章节、在场角色、滤镜和功能作答。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'fatalframe2remakepc303', '零 ～红蝶～ REMAKE', ['steam-3920610'],
    '2026 年 Windows Steam 完全重制版。人物、地点和功能用简体中文官方名称，旧版没有同样的玩法。',
    [
        _slot(1, '路到一半想先看哪里', '比较认路、保留探索感觉和回头补收集。', [
            ('逢坂家一带皆神村主线目标和岔路可见', '刚从逢坂家出来，路边还有岔口。你会按地图的目标走，还是先看看旁边已经能走的小路？', 'WORLD MENU STEAM ROUTE',
             (('按地图走，先把这一章要去的地方找对', 'g'), ('转一下小路，想自己弄清这片村子怎么连起来', 'w'))),
            ('黑泽家进入两层已访问的地图且仍有标记', '黑泽家一楼还有个道具标记，楼梯也已经能走。你会先看看一楼漏了什么，还是直接上二楼？', 'MENU ROUTE CN',
             (('把一楼补一下，想看看之前漏了什么', 'c'), ('上二楼，现在更想知道上面是什么地方', 'w'))),
            ('到达锳火堂后仍可调地图和原地环境', '第一次到锳火堂，你会先找地图上的下一处目标，还是在堂里看看蜡烛和双胞胎像？', 'SYSTEM MENU ROUTE',
             (('看地图，想知道从这里下一站去哪儿', 'navigation_information_review'), ('先看堂里，烛光映着那两座像有点难忘', 'a'))),
        ]),
        _slot(2, '先看哪一处新画面', '比较当下抓拍、看既有影片和辨认隐蔽空间。', [
            ('路过黑泽家时有短暂浮游灵且射影机可用', '黑泽家前闪过浮游灵。你会停下举机拍它，还是继续走这段路？', 'PHOTO ROUTE CN',
             (('停一下拍，想把这一刻收到灵体列表里', 'c'), ('继续走，先跟上这一章要去的方向', 'g'))),
            ('桐生家放映室已拾取一号胶卷且放映机有八号', '桐生家放映室，你捡到一号影片，机器里还有八号。你会先放刚捡的，还是看已经装好的？', 'ROUTE FILM',
             (('先放一号，想知道刚拿到手的那卷拍了什么', 'w'), ('先看八号，想弄清机器里为什么留着这卷', 'p'))),
            ('立花家纸门房支线地点已开放可用曝光', '回到立花家纸门房，曝光滤镜已经能找出这处藏起来的空间。你会现在拍，还是晚点回来？', 'CN SIDE LENS',
             (('现在拍，想看看真壁笔记还差哪一段', 's'), ('晚点回来，先把这一章正走的部分做完', 'g'))),
        ]),
        _slot(3, '找到一具人偶之后', '比较接受提示、自己找画面与继续先读当前故事。', [
            ('黑泽家院内已看见一具人偶而另一具未入镜', '黑泽家院里认出一具人偶，另一具还没找到。你会用灵视拍出红蝶提示，还是先自己找找？', 'PHOTO MAP SYSTEM',
             (('用灵视找提示，想先知道该朝哪边看', 'navigation_information_review'), ('自己绕一圈，找齐两具会更有意思', 'w'))),
            ('逢坂至立花通路两具人偶可同框且目标仍有效', '逢坂到立花的路上，两具人偶都看见了。你会停下找能同框的角度，还是先跟着目标往前？', 'PHOTO MAP MENU',
             (('停下找角度，想把这对人偶一起拍进去', 'c'), ('沿目标走，想赶紧知道后面发生了什么', 's'))),
            ('已经拍过几组人偶且灵体列表可查', '从桐生家拍到一对人偶后，你会马上进灵体列表看记录，还是记住那间房，往下一处走？', 'PHOTO MAP MENU',
             (('现在确认一下，想知道这次有没有记进去', 'navigation_information_review'), ('接着走，还想看看刚从门口见到的下一间', 'w'))),
        ]),
        _slot(4, '在蝴蝶灯笼前做什么', '比较保存时机、兑换用途和自己安排道具。', [
            ('已读到支线后站在有灯笼且当前无灵体的黑泽家', '看见黑泽家能用的蝴蝶灯笼，你会先另存一份，再去走接下来的路，还是直接往前？', 'SAVE ROUTE CN',
             (('另存一份，想留住这章刚到这个地方的进度', 'y'), ('直接走，想顺着刚才那段先看下去', 's'))),
            ('点数同时能兑换护身符与拍照模式物品', '灯笼的兑换项目里，护身符和拍照用的小道具都能换。点数只够一样，你选哪个？', 'SAVE SYSTEM MENU',
             (('护身符，想在下一段用上它的效果', 'b'), ('拍照道具，想给刚才拍的场景换个样子', 'a'))),
            ('已有本体服装，蝴蝶灯笼服装菜单开放', '蝴蝶灯笼旁已能换服装。你会试刚解锁的那套，还是保留澪和茧一直穿的衣服？', 'SAVE PC WORLD',
             (('试新的，想看看她们走在村里换个样子是什么感觉', 'a'), ('穿原来的，这一趟想一直保留认识她们时的样子', 's'))),
        ]),
        _slot(5, '现在怎么调手里的射影机', '比较操作练习、留存道具和调整配置。', [
            ('前期念珠能够在焦点点数或手动对焦选一项', '念珠只打算先用在一项上。你会给射影机多加焦点，还是开手动对焦？', 'LENS STEAM SYSTEM',
             (('先加焦点，想保留现在已经顺手的拍法', 'b'), ('手动对焦，想自己试试对得准不准', 't'))),
            ('已持空珠且射影机已有强化可重置', '拿到空珠后，你会重置之前的射影机强化试一套新搭配，还是先把空珠留着？', 'LENS MENU',
             (('现在重置，想把之前没试过的玩法配起来', 'b'), ('留着，眼下这套还能用，想等真的需要再改', 'y'))),
            ('已继承过的新游戏允许快速试设置', '举射影机时，你会继续用长按，还是在设置里改成点一下举起、再点收起？', 'TITLE STEAM MENU',
             (('用长按，手松开就能回到走路的视角', 't'), ('用切换，举着相机时能腾开手去调对焦', 'b'))),
        ]),
        _slot(6, '澪和茧一起时先做什么', '比较牵手陪伴、检查环境和选择补给。', [
            ('姐妹同行且澪体力未满并持万叶丸', '茧就在旁边，澪还没回满体力，手上也有万叶丸。你会牵手慢慢缓过来，还是用道具接着走？', 'SYSTEM MOVE STEAM',
             (('牵手，想一起歇一下，也省下一份道具', 'r'), ('用万叶丸，想尽快接着往目标走', 'g'))),
            ('两姐妹重新同行后周围可调查且可牵手', '在立花家重新会合后，茧就在手边，眼前的走廊也能调查。你会先牵手，还是先看附近？', 'ROUTE CN STEAM MOVE',
             (('牵手，想先把刚找到的人照应好', 'r'), ('先调查走廊，想弄清接下来怎么走', 'w'))),
            ('姐妹尚同行可用手电筒且道路较暗', '和茧进了较暗的一段，手电筒还能用。你会打亮看看墙边，还是牵着她先走完这段？', 'MOVE STEAM SYSTEM',
             (('打亮，想看墙边有没有先前没看见的东西', 'w'), ('先牵手，两个人一起走过这段更放心', 'h'))),
        ]),
        _slot(7, '一条新支线现在跟不跟', '比较立刻继续、资料整理和等待能一起完成时再做。', [
            ('逢坂家支线照片和日记已获得安全时段', '拿到逢坂家的旧照片和笔记后，你会先打开资料读一遍，还是出去沿刚出现的剧情提示继续？', 'SIDE MENU SYSTEM',
             (('读一下资料，想先知道照片指的是谁', 'navigation_information_review'), ('沿新提示走，想直接去见下一段的样子', 'w'))),
            ('黑泽家第三章唤回书架后获碎掉的天蓝石', '黑泽家书架旁捡到碎掉的灵石。你会先翻支线列表确认真壁的进度，还是继续做这一章的事？', 'CN SIDE POST UPDATE',
             (('确认真壁的进度，想知道后面还能在哪里见到他', 'navigation_information_review'), ('先接着走，等看完这一章再回头理', 'g'))),
            ('立花千岁线开启且储藏室段落当前可达', '千岁的线索已经能跟到立花家储藏室。你会现在去看看，还是先回村里做别的？', 'SIDE CN POST',
             (('去储藏室，想听听她和哥哥之前发生了什么', 's'), ('先回村里手头那条路，等空下来再回来', 'y'))),
        ]),
        _slot(8, '想给这一段留个什么画面', '比较做图、记录保护和持续体验游戏。', [
            ('已到没有灵体的收藏画面且拍照模式可用', '村口这会儿能开拍照模式。你会调个外框把雾里的房子留下，还是继续走，先亲眼看里面？', 'MENU SYSTEM PC',
             (('调外框，想把第一眼见到的村子存下来', 'a'), ('继续往前，想亲自走到房子跟前', 'w'))),
            ('整理照片临时储存中已有想留的浮游灵照片', '整理照片时看到一张临时存的浮游灵照片。你会用“存储并锁定”，还是先让它留在临时区？', 'MENU PHOTO',
             (('锁起来，下次想再回来看看这次拍到的样子', 'c'), ('先放临时区，想等看完这一章再挑最想留的', 'y'))),
            ('点数换过拍照用贴纸并在可使用拍照模式的场景', '换了贴纸后，回到能拍照的场景。你会给这张图加点东西，还是保持当时亲眼看到的样子？', 'MENU SYSTEM SAVE',
             (('加个贴纸，用自己的方式留住那点怪气氛', 'i'), ('保留原样，觉得这一幕本来的光线就够了', 'a'))),
        ]),
        _slot(9, '想到姐妹，最记得哪一处', '比较照顾、跟随、人物关系和相聚。', [
            ('开篇红蝶经过林中然后姐妹入村', '开头茧跟着红蝶走时，你最记得澪先去找姐姐，还是被红蝶带进陌生地方的感觉？', 'PC WORLD SYSTEM ROUTE',
             (('记得澪要跟上姐姐，两个人的关系一开头就看得出来', 'r'), ('记得红蝶出现后，树林里忽然像另一个地方', 'a'))),
            ('姐妹在虚构村中遇到危机仍牵手的重制段落', '回想第一次主动牵住茧，你更记得澪终于能缓过来，还是两个人一起停下来的那点安静？', 'WORLD SYSTEM MOVE WII',
             (('记得牵手后澪能恢复，姐妹真的可以照应彼此', 'r'), ('记得那点安静，在村子里很难遇到', 'h'))),
            ('立花家树月房屋内姐妹前后再次找到彼此', '在树月房间那段再次见到茧时，你更挂念她怎么来到这里，还是澪终于不用一个人找了？', 'ROUTE CN WORLD',
             (('挂念茧这一路的遭遇，想再捋一遍她留下的踪迹', 's'), ('想起澪看到姐姐就在眼前时，总算放心一点', 'r'))),
        ]),
        _slot(10, '村里哪处留得最深', '比较光线和空间体验、地点由来与角色痕迹。', [
            ('第八章走过老树与阴冢的竹林', '回想阴冢，留在脑子里的是竹子围住小路的画面，还是那处拿到的真壁调查笔记？', 'SYSTEM CN ROUTE',
             (('竹林的画面，走近时周围一下安静下来', 'a'), ('真壁的笔记，把之前没懂的一段村史连上了', 's'))),
            ('进入锳火堂后记录双像烛光画面', '记起锳火堂时，你先想到的是烛光和影子，还是放在一起的那两座像？', 'SYSTEM MENU',
             (('烛光和影子，整个地方最先在眼前浮出来', 'a'), ('那两座像，想到村里用了多少次成对的东西', 'p'))),
            ('走过由桐生家与立花家连接的天之桥', '走过连着桐生家和立花家的天之桥后，你更记得桥本身的样子，还是看到两座宅子原来这么近？', 'CN ROUTE MENU',
             (('桥本身，走在宅子之间的感觉很奇怪', 'a'), ('两家之间确实连着，回想时想把平面图再捋清', 'navigation_information_review'))),
        ]),
        _slot(11, '收集时哪一瞬间最难忘', '比较拼齐、拿到资料与用新功能重读。', [
            ('逢坂家找到开篇相关的文书和照片', '回想逢坂家那张旧照片，你先记得它出现的位置，还是读懂照片和那篇笔记讲的是一件事？', 'SIDE ROUTE MENU',
             (('记得放照片的房间，后来再进去一下就认出来', 'a'), ('记得对上资料的那一下，前面一段突然读懂了', 'p'))),
            ('完成两具人偶同框后点数兑换新物品开放', '第一次发现双胞胎人偶拍齐能多换东西，你更满意拍成了一张，还是有了新东西可以换？', 'PHOTO SAVE SYSTEM',
             (('对准两具才按下去，那张自己拍成了最满意', 't'), ('看见多一项能换，会想继续把剩下的也拍了', 'c'))),
            ('射影机第一次照出地缚灵后获得掉落', '曝光滤镜第一次照出本来看不见的地缚灵，你更记得画面忽然变了，还是发现还有额外物品可收？', 'PHOTO SYSTEM LENS',
             (('记得画面，举起射影机前没想到那里还有东西', 'a'), ('记得多拿到的物品，后来看到提示就会想去看一下', 'c'))),
        ]),
        _slot(12, '看完以后还想回去做什么', '比较高难挑战、通关继承和补全人物理解。', [
            ('第一次通关后同时可选继承存档或选择章节', '通关以后，你更想继承射影机重看姐妹进村，还是选章回去补一段没读完的支线？', 'POST MENU WORLD',
             (('继承重来，想拿着射影机重走进村的一路', 'f'), ('回单独一章，想补上上次没来得及看的角色', 's'))),
            ('通关后开新档可选 NIGHTMARE 与其他难度', '看完一个结局后，NIGHTMARE 已经开了。你更想试新难度，还是继续熟悉的难度去看其余故事？', 'POST TITLE SYSTEM',
             (('试 NIGHTMARE，想看看这次能把相机用到什么程度', 'k'), ('留在熟悉的难度，有几条人物线想先弄明白', 's'))),
            ('已经亲见 2026 重制特有结局和天野月曲目', '看过重制版新增的收尾后，你先记住的是天野月那首《Utsushie》，还是姐妹在结局里的样子？', 'PC SYSTEM WORLD',
             (('记得歌，第一次听它配在结尾的位置很贴', 'a'), ('记得姐妹，她们走过的那些地方一下都回来了', 'r'))),
        ]),
    ],
    notes=(
        '只覆盖 2026 年重制，2003 原版和 2012 Wii《零 ～真红之蝶～》另论。'
        '已核正式 Steam 发行、官方简中 Web 手册和更新。保持双胞胎故事、虚构影像与探索选择。'
    ),
)]
