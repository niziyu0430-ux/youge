"""Life is Strange Remastered, 2022 Steam desktop first game (1265920)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('LS311_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam 简中：Life is Strange Remastered',
            'https://store.steampowered.com/app/1265920/Life_is_Strange_Remastered/?l=schinese',
            'official_product', 'Deck Nine 2022 年 Windows 重制版|麦克斯、克洛伊、阿尔卡迪亚湾|初代独立条目',
            '合集销售不改变题包所对应的 AppID。'),
    _source('BUNDLE', 'Steam：合集另一件产品 Before the Storm Remastered',
            'https://store.steampowered.com/app/1265930/?l=schinese', 'official_product',
            '1265930 与 1265920 是合集中的两个游戏|初代的麦克斯与回溯',
            '前传仅作识别依据。'),
    _source('LAUNCH', 'Square Enix 2022 年发行公告',
            'https://press.na.square-enix.com/LIFE-IS-STRANGE-REMASTERED-COLLECTION-OUT-NOW',
            'official_product', '两部的分工|表情动捕|新光照和画面|Steam 平台原生发布',
            '只用初代的改动。'),
    _source('SE', 'Square Enix：重制版所含音轨与改动',
            'https://www.square-enix-games.com/en_EU/home/life-strange-remastered-collection-out-now',
            'official_product', '布景、表情、光照与原有歌曲|初代回溯',
            '不暗示原配乐是新作。'),
    _source('COMPARE', '官方初代过场对比：克洛伊卧室',
            'https://www.youtube.com/watch?v=ngYNq9AK780', 'official_gameplay',
            '克洛伊卧室同镜头对照|脸部动作、人物衣料、屋内画面',
            '不要求玩家也玩过旧版。'),
    _source('FOOTAGE', '官方重制合集预告中的初代画面',
            'https://www.youtube.com/watch?v=jY5neHkqT_Y', 'official_gameplay',
            '重制初代的阿尔卡迪亚湾、校园、麦克斯与克洛伊|成品原声',
            '混剪中只取本作可交叉核实镜头。'),
    _source('PLAY', '全流程核对：PC 版五集菜单、人物、选择',
            'https://gamefaqs.gamespot.com/pc/316029-life-is-strange-remastered/faqs/72371',
            'firsthand_gameplay_reference', '补拍模式、校内谈话、宿舍植物、餐厅、家庭、展厅、照片聚焦及真实选项',
            '旧文所述操作须用 2022 年实玩交叉核对。'),
    _source('ROUTES', '全流程核对：PC 版对话、日记和选择记录',
            'https://gamefaqs.gamespot.com/pc/316029-life-is-strange-remastered/faqs/72253',
            'firsthand_gameplay_reference', '章节选择、回溯、朋友圈与私密日记|小决定的选项及后续',
            '仅游戏情境，对结果不作人格判断。'),
    _source('PHOTOS', 'Steam 1265920 实玩：五集可选照片',
            'https://steamcommunity.com/sharedfiles/filedetails/?id=2993408638',
            'firsthand_gameplay_reference', '兔子、松鼠、酒家招牌、垃圾场、鱼缸、雪景、猫头鹰、展厅可选照片',
            '不问特定角度的答案；让玩家按取景偏好选。'),
    _source('RUN', '2022 重制版原作完整游戏实录',
            'https://www.youtube.com/watch?v=n-BDa8fbLCY',
            'firsthand_gameplay_reference', '五集重制版实机|照片、故事场景、场景画面与角色',
            '与同版本 Steam 图录交叉定位。'),
    _source('MODES', '重制版玩家实测：收藏模式与场景选择',
            'https://www.playstationtrophies.org/game/life-is-strange-remastered/guide/',
            'firsthand_gameplay_reference', 'Collectible Mode 在通关章节可以补拍而不改故事选项',
            '仅使用与 PC 版本实玩一致的功能。'),
    _source('STATS', '重制版实际章节选择比例记录',
            'https://life-is-strange.fandom.com/wiki/Game_Statistics_%28Life_is_Strange%2C_Remastered%29',
            'firsthand_gameplay_reference', '重制版章节末选择汇总和社区比例|Lisa 的浇水选项',
            '题面限定统计页确有显示时。'),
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
            'source_ids': ['LS311_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '按重制版初代里已经玩过的场面作答，可以换题。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'lisremasterpc311', '奇异人生 重制版', ['steam-1265920'],
    '2022 年 Deck Nine 的 Steam 原生 PC 初代重制。剧情场景、动作捕捉和重制画面独立出题。',
    [
        _slot(1, '日常里顺手做的一件事', '观察停下来照料、留意物件还是继续推进。', [
            ('宿舍窗边的丽莎', '麦克斯房里那盆叫丽莎的植物能浇水，你会现在浇吗？', 'PC PLAY STATS',
             [('顺手给丽莎浇一点', 'h'), ('留到下次回房，先出门', 'g')]),
            ('乔伊丝问早餐想吃什么', '在克洛伊家，乔伊丝问早餐想吃什么，你选哪样？', 'PLAY ROUTES RUN',
             [('选煎饼，去帮忙拿牛奶', 'h'), ('选培根煎蛋，去拿冰箱里的培根', 'g')]),
            ('在凯特的房间看看兔子', '去凯特房里还书时，桌旁的小兔子能拍照。你会先拍吗？', 'PLAY PHOTOS RUN',
             [('先和凯特说话，把书还了', 'r'), ('趁兔子在笼边，先给它拍一张', 'c')]),
        ]),
        _slot(2, '这件事要不要跟对方聊', '比较对具体会面、邀请与分享的取舍。', [
            ('课间沃伦的影院邀请', '在校园出口，沃伦约麦克斯去汽车影院看电影。你会怎么答？', 'PLAY ROUTES',
             [('答应一起去看', 'r'), ('婉拒，继续原先的行程', 'g')]),
            ('第四集丹尼尔考虑要不要参加派对', '丹尼尔还在想要不要去派对，你会劝他去吗？', 'PLAY ROUTES',
             [('劝他去凑凑热闹', 'r'), ('觉得他想留在外面也可以', 'h')]),
            ('双鲸餐厅外可以讲龙卷风', '双鲸餐厅外，那位女士问你是不是有话没说。你会告诉她龙卷风的事吗？', 'PLAY RUN',
             [('把自己看到的风暴说出来', 'r'), ('先把这件事留在心里', 'p')]),
        ]),
        _slot(3, '想把哪一张拍下来', '比较人物、动物和场景取景偏好。', [
            ('灯塔小径的鸟或长椅上的克洛伊', '灯塔小径上，石头旁有鸟，前面也能拍到克洛伊。你想先拍谁？', 'PHOTOS PLAY',
             [('先拍石头旁的鸟', 'c'), ('去长椅附近，拍克洛伊看海的背影', 'r')]),
            ('垃圾场里的车与鹿', '垃圾场校车旁有个取景点，附近还能看见一头母鹿。你想先拍什么？', 'PHOTOS PLAY RUN',
             [('给奇怪的旧校车拍一张', 'a'), ('先跟着母鹿看看', 'w')]),
            ('双鲸餐厅正面和背后', '双鲸餐厅外能拍招牌，也能绕到后面看那只狗。你先去哪里？', 'PHOTOS PLAY',
             [('留在正面拍双鲸招牌', 'a'), ('绕去后面找狗能入镜的角度', 'c')]),
        ]),
        _slot(4, '要不要回溯这一小段', '区分用回溯补一件小事还是接受当前进度。', [
            ('从伊凡那里看相册', '伊凡没让你看他的相册，这时还来得及回溯。你准备怎么办？', 'PLAY ROUTES',
             [('回去换个回答，再问他一次', 'p'), ('这回算了，接着逛校园', 'w')]),
            ('夜里长椅的松鼠', '夜里宿舍外，长椅上的松鼠跑开了。你会回溯来拍它吗？', 'PHOTOS RUN',
             [('倒回去，等松鼠回到长椅再拍', 'c'), ('先去找克洛伊，照片以后再补', 'g')]),
            ('卡车司机的拍照许可', '双鲸餐厅外跟司机聊完，没拿到拍他卡车的许可。你会再试吗？', 'PLAY PHOTOS',
             [('回溯到谈话前，再跟他聊一次', 'r'), ('略过卡车，接着把事办完', 'g')]),
        ]),
        _slot(5, '进入下一幕以前', '观察先看现场小事或靠近人物的习惯。', [
            ('博物馆里在楼梯边找角度', '展厅里能拍椅子边的访客，也能继续看墙上的参展作品。你先做什么？', 'PHOTOS PLAY RUN',
             [('先到访客那边寻一个拍照角度', 'w'), ('先慢慢看墙上的照片', 'a')]),
            ('科学教室的鱼缸与陈列架', '科学教室里，鱼缸和骨架都能拍。你会先挑哪样？', 'PHOTOS RUN',
             [('先拍被灯照亮的鱼缸', 'a'), ('先去骨架那里找角度', 'w')]),
            ('第四集在旧谷仓里', '旧谷仓里有只睡着的猫头鹰，你会先停下来取景吗？', 'PHOTOS PLAY',
             [('先给猫头鹰拍一张', 'c'), ('接着往里看，稍后再理照片', 'g')]),
        ]),
        _slot(6, '把这次见面多留一会吗', '比较听人、保留自己的停顿和直接推进。', [
            ('最后在餐厅见沃伦', '沃伦把派对合照放到柜台上，麦克斯可以给他一个拥抱。你会怎么道别？', 'PLAY ROUTES RUN',
             [('先抱一下，再跟他道别', 'r'), ('收下照片，直接跟他说再见', 'g')]),
            ('第四集长椅旁听老师或塞缪尔', '校园里格兰特老师和塞缪尔在同一张长椅上。你先找谁聊？', 'PLAY ROUTES',
             [('先听格兰特老师谈校园的事', 's'), ('先跟塞缪尔聊聊动物和松鼠', 'h')]),
            ('最后回到双鲸餐厅原来的座位', '第五集回双鲸餐厅，还能在原来的卡座坐一会儿。你会坐吗？', 'PLAY RUN',
             [('先坐会儿，想想第一次来这里', 'h'), ('直接去找沃伦，把话讲清楚', 'r')]),
        ]),
        _slot(7, '收集模式怎么用', '区分补照片、接着过故事和整理本集进度。', [
            ('完成第一集后要不要补拍', '第一集结束，手账里还有照片空位。你会先用收藏模式回去补拍吗？', 'PLAY MODES PHOTOS',
             [('先回第一集补一补漏掉的画面', 'c'), ('继续第二集，看第二天发生什么', 's')]),
            ('补拍时先选哪一处', '第二集的收藏模式里，宿舍外和垃圾场都有漏拍。你会先回哪边？', 'PC PLAY MODES PHOTOS',
             [('先回宿舍外，等等长椅上的松鼠', 'h'), ('先去垃圾场，补看错过的照片', 'c')]),
            ('第四集补拍回哪个场景', '第四集重开补拍，你更想先回谷仓附近，还是去海边看鲸？', 'MODES RUN PHOTOS',
             [('回谷仓附近，看看栅栏和鸟', 'w'), ('去海边，留一张鲸的画面', 'a')]),
        ]),
        _slot(8, '记录怎么读', '观察先核对当场结果或先延续叙事。', [
            ('第二集结尾的统计比例', '第二集结尾显示了选择比例，你会停下来看其他人怎么选吗？', 'STATS PLAY',
             [('先比一下自己的选择和多数人', 'f'), ('看过自己的选项就直接进下一集', 's')]),
            ('开学日的日记和短信', '第一集出了教室，手账里能看到麦克斯的记录和短信。你先翻哪边？', 'PLAY ROUTES',
             [('翻日记，读她刚回学校的心情', 's'), ('先看短信，了解朋友发来的消息', 'r')]),
            ('深夜选拍照片的手账', '第三集夜里拍了照片，手账还留着其他空位。你会现在打开比一下吗？', 'PLAY PHOTOS RUN',
             [('先看手账，认一认还缺的几张', 'c'), ('先把这一幕走完，有空再检查', 'g')]),
        ]),
        _slot(9, '重制过场的变化', '比较注意人物动作、场景用光和细部表演。', [
            ('初次回溯后课堂近景', '重制版第一次回到课堂，哪一处让你更能感觉到麦克斯慌了？', 'PC BUNDLE LAUNCH FOOTAGE RUN',
             [('她重新坐回座位时的脸和眼神', 'r'), ('课堂突然恢复平静的画面', 'a')]),
            ('重制版克洛伊卧室', '重制版到克洛伊卧室，哪一部分更容易让你想起那场戏？', 'COMPARE LAUNCH',
             [('两个人说话时克洛伊的细小表情', 'r'), ('两人待在房间里的光和家具', 'a')]),
            ('重制版校园的白天与夜晚', '想起重制版的布莱克韦尔，你更记得白天的草地，还是夜里的宿舍外？', 'SE LAUNCH RUN PHOTOS',
             [('白天的树和草地，显得这里有人在生活', 'h'), ('夜里的路灯和阴影，校园像变了样', 'a')]),
        ]),
        _slot(10, '画面和声音哪个留下来', '了解构图、声音和角色表情给玩家的不同印象。', [
            ('灯塔与海风', '重制版灯塔那段，你更喜欢沿路看到的海面，还是两人在长椅说话时的气氛？', 'SE LAUNCH PHOTOS RUN',
             [('走上去时看见的海和光', 'a'), ('两个人终于能坐下来讲话', 'r')]),
            ('另一条时间线里的合照', '另一条时间线去克洛伊家，你最想回想哪个细节？', 'PLAY RUN LAUNCH',
             [('家里的照片摆在原来熟悉的地方', 'a'), ('克洛伊和麦克斯说话时的感觉变了', 's')]),
            ('展厅里麦克斯看见自己作品', '麦克斯在展厅看到自己的作品，最能留住你的是什么？', 'PLAY RUN',
             [('照片挂在墙上的那一刻', 'a'), ('她看见作品时的反应', 'r')]),
        ]),
        _slot(11, '一段关系怎么留在心里', '区分对话、共同经历与观察对方变化。', [
            ('乔伊丝与厨房生活', '说起重制版里的乔伊丝，你更记得她在双鲸餐厅工作，还是在家里给麦克斯做早餐？', 'PLAY RUN SE',
             [('记得她站在熟悉的餐厅柜台后', 's'), ('记得在厨房聊起两人以前的事', 'r')]),
            ('两人重新坐一起', '若只重看麦克斯与克洛伊重逢后的一个地方，你选双鲸餐厅，还是垃圾场？', 'PLAY RUN',
             [('餐厅，想看两人怎么谈起回溯', 'r'), ('垃圾场，想看两人怎么各自找事做', 'w')]),
            ('沃伦手里的派对照片', '回想沃伦留着的那张派对照，你更在意照片怎么派上用场，还是他怎么把照片交给麦克斯？', 'PLAY ROUTES RUN',
             [('照片把故事接回了前面那晚', 'p'), ('他相信麦克斯，让她自己决定', 'r')]),
        ]),
        _slot(12, '为什么愿意再进阿尔卡迪亚湾', '比较回去看重制表演、留意地点和改选一次。', [
            ('再看重制进行处或再读故事', '再开一次重制版，你更想看人物表情，还是重听麦克斯和克洛伊聊天？', 'COMPARE LAUNCH FOOTAGE',
             [('挑几场对话，留意人物看向哪里', 'a'), ('沿故事慢慢走，听她们说了什么', 's')]),
            ('重新看双鲸室内天气变化', '双鲸餐厅在不同章节有不同天色，你最愿意重看刚到镇上，还是风暴临近那一幕？', 'PLAY RUN SE',
             [('日常营业时，想看看那些熟面孔', 'h'), ('外面起风时，想看看餐厅里的变化', 'a')]),
            ('改写一集或回看手账', '重开一集时，你更想把一个选择做得不同，还是读当时那几页手账？', 'BUNDLE PLAY ROUTES MODES',
             [('换个回应，看看当场的反应', 'w'), ('把原来走过的故事再理清', 'p')]),
        ]),
    ],
)]
