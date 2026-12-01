from question_authoring import SIGNALS, pack


PREFIX = 'YOZD'
CN = 'https://manual.sega.jp/ryu-zero/cs/index.html'
FAQ = 'https://gamefaqs.gamespot.com/pc/562189-yakuza-0-directors-cut/faqs/74451/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('PC', 'SEGA Steam 导演剪辑版商品', 'https://store.steampowered.com/app/2988580/Yakuza_0_Directors_Cut/?l=tchinese', 'official_store', '2988580、Windows、导演版新增片段、简中字幕与中文配音。', '独立商品。'),
    reference('BUILD', 'Steam Windows 导演版公开分支', 'https://steamdb.info/app/2988580/depots/', 'platform_metadata', '当前 public 21476300。', '用于限定版本。'),
    reference('PATCH', 'SEGA Steam 1.15 更新和版本公告', 'https://steamcommunity.com/app/2988580/allnews/', 'publisher', '1.15 更新，Steam 独立版本及普通版版本变化。', '保留可单人玩的正式部分。'),
    reference('OLD', 'SEGA_ATLUS 原版与导演版说明', 'https://www.bilibili.com/opus/1140224700838838278', 'publisher', '2025-12-09 起 Steam 导演版上架，与此前原版分开。', '仅限定版本。'),
    reference('RELEASE', 'RGG Studio Steam 正式日期与新增内容', 'https://ryu-ga-gotoku.com/asia_en/info/detail/003598.html', 'developer', '2025-12-09 亚洲日期、中文配音、导演剪辑追加分镜。', '原版也有的玩法须核此应用仍收录。'),
    reference('OFF', 'RGG Studio 导演版简中官网', 'https://ryu-ga-gotoku.com/zero-directorscut/cn/', 'developer', '“神室町金钱岛”“苍天堀酒乐岛”、主要角色、地图和小游戏。', '只用于正片和街头娱乐。'),
    reference('CITY', 'SEGA 导演版官方手册：自由探索', CN, 'developer', '小地图颜色、支线事件、公共电话、道具箱、出租车与餐馆。', '不使用特定硬件按键。'),
    reference('CAM', 'SEGA 导演版官方手册：操作和镜头', 'https://manual.sega.jp/ryu-zero/en/index.html', 'developer', '第一人称视角、自由探索地图、暂停、营业桌位镜头。', '街道与营业视角；不假定独立照片模式。'),
    reference('STORY', 'SEGA 角色、剧情及平行城市', 'https://ryu-ga-gotoku.com/zero-directorscut/asia_en/', 'developer', '桐生、真岛、一坪空地、神室町和苍天堀。', '措辞限角色和日常互动。'),
    reference('DC', '导演版新增过场分章实录', 'https://www.youtube.com/watch?v=PFkcooMkkOw', 'firsthand_gameplay', '五段新过场；时间轴 17:06、20:42 为结局新增分镜。', '与 PC 正式中文全程交叉，不采用其他平台操作。'),
    reference('PLAY', 'Steam 导演版简中正篇录屏', 'https://www.bilibili.com/video/BV1p6mJByEXT/', 'firsthand_gameplay', '2025-12-09 PC 简中故事、镜头、配音和尾声。', '题面按 Steam 实机。'),
    reference('BUS', '导演版第 5 章与金钱岛首轮经营实录', FAQ + 'chapter-5-an-honest-living', 'firsthand_gameplay', '山野井、杉田大楼、先收款与进一步买店、支线成员。', '只取游戏菜单。'),
    reference('ADVICE', '金钱岛人物和投资菜单实录', FAQ + 'your-staff', 'firsthand_gameplay', '经理、顾问、店铺投资档位、结算。', '与导演版官网保留经营交叉。'),
    reference('CAB', '导演版酒乐岛训练与装扮实录', FAQ + 'preparing-your-platinums', 'firsthand_gameplay', 'Sunshine、雪希、训练对话、卡拉 OK、迪斯科、换装。', '不套原版主线以外的玩法。'),
    reference('KARA', '导演版卡拉 OK 曲目和选项实录', FAQ + 'karaoke', 'firsthand_gameplay', '桐生和锦山、真岛、Baka Mitai、24 小时灰姑娘、伴唱与成绩。', '仅曲名与玩法。'),
    reference('MINI', '导演版四驱车配件与小游戏实录', FAQ + 'pocket-circuit', 'firsthand_gameplay', '四驱赛配件、赛道练习、竞速记录与支线。', '只写屏幕里的四驱车。'),
    reference('SIDE', '导演版街头支线与店员实录', FAQ + 'chapter-2-substories', 'firsthand_gameplay', '便利店美穗、Mach Bowl 江美里、游戏厅与手办支线。', '逐个名字核对出现条件。'),
    reference('DISCO', 'RGG 舞厅演出与曲目实机研究', 'https://revistas.ulusofona.pt/index.php/ijgsi/article/download/10248/6114#page=12', 'firsthand_gameplay', '玛哈拉贾舞厅、《Friday Night》和独立节奏舞蹈。', '与导演版官方保留的舞厅交叉。'),
    reference('ABOUT', '导演版菜单、回放和通关后入口', FAQ + 'menus', 'firsthand_gameplay', '回放、第一人称镜头设置、本地小游戏、通关后自由逛街。', '与官方导演版手册互证。'),
]


SLOTS = [
    ('街上这一趟怎么走', '利用双城市、彩色地图和途中活动设置具体选择。', [
        ('桐生在神室町，地图上有蓝色剧情点，前面也有紫色娱乐点。你先去哪？', 'CITY OFF PLAY',
         [('先去蓝色点，想看看一坪空地的线索怎么接', 's'), ('去娱乐点，趁这一段自由时间玩点别的', 'w')]),
        ('真岛在苍天堀河边。你是搭出租车去约好的地方，还是从河边一路走过去？', 'CITY STORY PLAY',
         [('坐车，想快点接上真岛这章的故事', 'q'), ('从河边走，顺便看看霓虹招牌和路上的人', 'h')]),
        ('过神室町千两通时，地图上刷出一个支线图标。你会停下看看，还是先沿主线走？', 'CITY SIDE PLAY',
         [('停下来，很想知道这条街今天又遇到谁', 'w'), ('先走主线，故事到了这里想把它接完', 's')]),
    ]),
    ('导演版的演出怎么体验', '辨别导演版配音、可切镜头和街头 HUD。', [
        ('这次开导演版，语音能选中文或日语。桐生和真岛交替出场时，你会选哪种？', 'PC RELEASE PLAY',
         [('选中文，想边看表情边听懂两个人说的话', 's'), ('选日语，想听原演员的语气和两地的说话差别', 'a')]),
        ('苍天堀河边可以切到第一人称。你会放慢脚步看看招牌，还是继续跟着真岛走？', 'CAM CITY STORY',
         [('切过去，想认真看看这一带的街景', 'w'), ('照原视角走，喜欢看真岛在街上跑起来的样子', 'r')]),
        ('熟悉一段神室町之后，小地图可在暂停菜单隐藏。你会关一会儿，还是继续开着？', 'CITY CAM PLAY',
         [('关着逛一段，想试试靠街上招牌认路', 'i'), ('开着，找支线和保存点更省心', 'q')]),
    ]),
    ('中途停一下要做什么', '电话、寻呼机和友情事件分别映射可验证的动作。', [
        ('神室町的电话亭就在路口。你先把道具放进箱子再走，还是保留手里的东西接着逛？', 'CITY OFF',
         [('先放进箱子，剩下还要用的带在身上', 'y'), ('先走，想把沿路看到的事一口气逛完', 'w')]),
        ('桐生的寻呼机亮了，旁边还有刚发现的店。你会先看谁留了消息，还是进去看看？', 'CITY BUS PLAY',
         [('先看消息，想知道谁又找来了', 's'), ('先进店，路过这里好多次还没进去过', 'w')]),
        ('去找美穗时，正篇目的地也在小地图上。你先去便利店续她的友情，还是先往剧情点去？', 'CITY SIDE PLAY',
         [('先找美穗，想听她上次那件事后来怎么样', 'o'), ('先往剧情点走，美穗线可以下回再接', 'q')]),
    ]),
    ('神室町金钱岛先忙哪笔', '按本作收款、顾问和招聘页面做有限选择。', [
        ('杉田大楼刚能收一轮房产收益，账上的钱也够收一家新店。你先扩地盘，还是先升级现有店？', 'BUS ADVICE OFF',
         [('先买店，想看看新开一块经营范围会怎样', 'g'), ('先升级，想让这几家已经有的店多产一点', 'y')]),
        ('两个顾问都能帮手。一个更适合眼前这家店，另一个是刚在街头支线遇到的人。你想先用谁？', 'ADVICE BUS OFF',
         [('先用合适的顾问，想看到这次投资的效果', 'f'), ('让新认识的人试一回，想让他参与我的公司', 'o')]),
        ('收款还在跑。你会留在事务所看准下一笔要投哪家，还是趁空上街找能加入的人？', 'BUS ADVICE OFF',
         [('先看店铺进度，下一轮资金已经想好要用在哪', 'q'), ('先上街，遇到新的人也许会带来别的安排', 'w')]),
    ]),
    ('阳光俱乐部开门之前', '用班次、造型和角色互动表现经营取舍。', [
        ('苍天堀酒乐岛开门前，雪希可以继续训练，也能先去改下一轮营业的排班。你选哪边？', 'OFF CAB CAM',
         [('先陪雪希训练，想看看她后来会怎么答客人', 'o'), ('先把排班排好，想在今天把营业节奏弄顺', 'y')]),
        ('雪希的着装页开了。你会先配自己喜欢的发型饰品，还是参考当前区域的客人偏好搭？', 'CAB OFF',
         [('先搭自己喜欢的，看哪一身很像雪希本人', 'a'), ('看营业区偏好，想试试换一套结果会不会变', 'b')]),
        ('今天的阳光俱乐部已收工。你要出去谈一家合作店，还是留店里看看下回的营业阵容？', 'OFF CAB CAM',
         [('出去谈合作，想让新一带的人也知道这家店', 'o'), ('先看谁进下一班，想减少开场后手忙脚乱', 'y')]),
    ]),
    ('卡拉 OK 下一首怎么选', '使用两座城市、已实装曲目和演出反馈。', [
        ('桐生刚唱过《Baka Mitai》，离自己的最好成绩差一点。你会再唱一次，还是换首平时少听的？', 'KARA OFF PLAY',
         [('再唱这首，刚才没押准的地方还记得', 't'), ('换首新歌，想看看角色会演出什么画面', 'a')]),
        ('真岛在卡拉 OK 可以唱《24 小时灰姑娘》，也到了雪希训练里要唱歌的那一回。你更期待哪一种？', 'KARA CAB OFF',
         [('先演自己的歌，想把那段反差很大的舞台再看一遍', 'a'), ('接雪希的训练，想听她唱完再把手上的伴奏跟好', 'o')]),
        ('和锦山唱过《Judgement》后，成绩历史里有刚才那次。你想重唱冲分，还是留着分数去看别的互动？', 'KARA PLAY ABOUT',
         [('重唱，想把自己上一回没做好的段落接起来', 'k'), ('先去看别的互动，这次和锦山一起唱已经够有意思', 's')]),
    ]),
    ('街里的小游戏只玩一场', '分别使用四驱车、街机和舞厅。', [
        ('四驱车在弯道出了问题。你会调整现有配件再试同一条赛道，还是先去跑另一个级别？', 'MINI OFF CAM',
         [('再试同赛道，想知道刚改的那一件到底有没有用', 'f'), ('换一级，想早点见到赛道有哪些不同', 'w')]),
        ('进了 SEGA 游戏厅，眼前能玩《Out Run》，也能试抓娃娃。你会先坐哪里？', 'CAM CITY OFF',
         [('玩《Out Run》，喜欢把同一程的操作越来越练顺', 't'), ('去抓娃娃，看是不是能添一个没拿过的摆件', 'c')]),
        ('玛哈拉贾舞厅里，《Friday Night》刚跳完。你再跳一遍练没踩稳的点，还是换歌听个新节奏？', 'DISCO OFF CITY ABOUT',
         [('再跳原曲，想把断掉的那一小段接起来', 't'), ('换歌，今天想多体验几种舞台气氛', 'a')]),
    ]),
    ('手里的故事还差一段', '用剧情回放、两线切换和通关后自由入口各出一题。', [
        ('神室町故事正讲到桐生见到立华。你会把这段对话完整听完，还是在看懂后快进到接下来的探索？', 'CITY STORY CAM',
         [('听完，想听立华每次停顿和桐生的反应', 's'), ('知道意思后继续，想尽快回街上找新的线索', 'q')]),
        ('从桐生换到真岛前，你已保存进度。你想继续新章，还是回标题的“回忆”补一段过场？', 'ABOUT CITY STORY CAM',
         [('接新章，想趁着记得神室町线看看另一边', 'w'), ('回看，先把刚出现的几个人和关系理清', 'p')]),
        ('通关后能开自由漫游。你会先回苍天堀补酒乐岛，还是回标题的“回忆”补导演版过场？', 'ABOUT DC OFF',
         [('先开自由漫游，俱乐部还有想认识的人', 'o'), ('先回看片段，想看看是不是漏了真岛故事的一笔', 's')]),
    ]),
    ('回想两条城市线', '把场景、剧情关系和回游选择分开。', [
        ('头回从神室町切到苍天堀时，你先记住了两地的街景差异，还是桐生和真岛解决事情的方式？', 'STORY PLAY CITY',
         [('记住了街景，河边一出现就像走到另一座城', 'a'), ('记住了两个人，后来一直想知道他们怎么联系上', 's')]),
        ('桐生和锦山在同一处卡拉 OK 的那段，你最想回忆的是两人的关系，还是一下从正篇气氛转进歌里的反差？', 'PLAY KARA STORY',
         [('两人的关系，这样轻松地同场让我更能记住他们', 's'), ('转到演出的反差，画面一换特别好记', 'a')]),
        ('逛过两边的街以后，你更想看神室町晚上亮起来的街，还是苍天堀过桥时能看见的河面？', 'OFF CITY PLAY',
         [('神室町的夜街，招牌和店铺越逛越有意思', 'w'), ('苍天堀桥上，走慢一点看水面也舒服', 'h')]),
    ]),
    ('经营时哪件事让你回去', '真实结算、店里的伙伴和区域推进三种回顾。', [
        ('金钱岛第一次结完一轮，你最记得收益真的涨了，还是在街上认出来哪家店归了桐生？', 'BUS ADVICE OFF',
         [('数字涨了，前面做的安排一下能看见效果', 'f'), ('记住了那家店，回到街上发现这地方多了自己的经历', 'r')]),
        ('雪希训练过几次后，最难忘的是她说话比刚来时从容，还是整个班次终于被你安排得很顺？', 'CAB OFF',
         [('她的变化，从对话里能看到她在一点点长进', 'g'), ('班次的变化，回顾起来才知道哪些决定帮上了忙', 'y')]),
        ('阳光俱乐部扩到新区域后，你最记得合作店一块块亮起来，还是训练以外大家一起松口气的时刻？', 'OFF CAB PLAY',
         [('亮起来的进度，感觉这座店真是从小一点点做起来', 'g'), ('店里的人，在营业以外聊起来的样子更难忘', 'o')]),
    ]),
    ('街头小游戏留下什么', '四驱、节奏与友情支线有分别可选经历。', [
        ('四驱车跑出想要的成绩以后，你更记得改对最后一件配件，还是终于有一圈没被甩出赛道？', 'MINI OFF',
         [('改对配件，之前几次尝试终于对上了', 'b'), ('顺顺跑完的一圈，差点以为又会飞出去', 'f')]),
        ('几次卡拉 OK 后，留在脑子里的是某句节拍终于合上，还是那段演出一开就很像这个人？', 'KARA PLAY',
         [('按准那一拍，自己跟上之后还想再来一遍', 't'), ('画面和角色很配，过完正篇也想回去看', 'a')]),
        ('在保龄球馆和江美里熟悉以后，你更记得自己打出好成绩，还是她后来记得你常来？', 'SIDE CITY ABOUT',
         [('打出成绩，之前练的几球有了看得见的进步', 'k'), ('她认得你，熟店会有熟人这点很像在那住过', 'o')]),
    ]),
    ('这一版里的尾声', '用导演新增内容和可替换的早期角色记忆结题。', [
        ('导演版最后多了一段牧村实的尾声。看完之后，你更记得手表的细节，还是她往后过自己生活的感觉？', 'DC PLAY RELEASE',
         [('手表，在前面见过的东西终于有了回音', 's'), ('她的生活，觉得她终于能作为自己走下去', 'r')]),
        ('导演版尾声还有真岛打电话的一段。你更想回想这段补了哪些人物关系，还是当时留给你的情绪？', 'DC PLAY STORY',
         [('人物关系，电话连起了此前没说透的几个角色', 'p'), ('那段气氛，真岛没把想说的话全说出来', 's')]),
        ('没到结局前，真岛作为苍天堀店长率先出场。你更记得他对人的态度，还是店和街看上去的反差？', 'STORY OFF PLAY',
         [('对人的态度，第一次见他和想象的就不一样', 's'), ('店门里外的反差，苍天堀的样子从那刻才立起来', 'a')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按原生 Steam《人中之龙０ 誓约的场所 导演剪辑版》和自己玩过的章节、经营与小游戏作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.yakuza-0-directors-cut', '人中之龙０ 誓约的场所 导演剪辑版', ['steam-2988580'],
    'SEGA/RGG Steam Windows 导演剪辑版（2025-12-09 亚洲日期，1.15 / public 21476300）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('正式简中游戏名按 SEGA 商店；原 PC 发布 638970 单独。',
           '题目采用导演剪辑版角色、双城、第一人称街景、经营、小游戏和新增尾声。',
           '本篇只使用单人模式。'),
)]
