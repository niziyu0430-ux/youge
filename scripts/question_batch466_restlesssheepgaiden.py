"""《失眠的羊与孤独的狼〈外传〉》Windows 独立五短篇题包。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("SHEEPG_STORE", "Steam 简中独立外传",
           "https://store.steampowered.com/app/2947980/The_Restless_Sheep__The_Lone_Wolf_Woolly_Eyes_GAIDEN/?l=schinese",
           "official_store", "外传五篇、2017年12月歌舞伎町、淑丽霏、同组角色、直播主，新旧角色的关联"),
    source("SHEEPG_PUB", "Shiravune 正式外传产品页",
           "https://shiravune.com/archives/6559",
           "official_product", "独立发行、五篇、不晚于本篇之后的同一背景、简繁文字日语语音"),
    source("SHEEPG_PLAYER", "Steam 同 App 的中文五篇实读记录",
           "https://store.steampowered.com/app/2947980/?l=schinese",
           "firsthand_gameplay", "泽越止水评测区，第二篇三人寻宝、第三篇棒球和纱雪、第四篇直播、共同吃饭的场景"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("return", "五篇共同舞台和读短篇的第一步", (
        ("外传回到 2017 年 12 月的歌舞伎町。你会先注意什么？",
         "看看旧街坊这次碰到哪件小事|认认换到短篇后熟场景怎样呈现", "o a", "SHEEPG_STORE SHEEPG_PUB"),
        ("重新见到蓟和“我”，故事从熟悉的人结识后接起。你最想先看什么？",
         "两人在日常里如何说话|这次会有谁加入他们", "o w", "SHEEPG_STORE SHEEPG_PLAYER"),
        ("知道这趟是五篇短故事，你会怎么安排阅读？",
         "每晚看完一篇再停|连读几篇，顺手留意它们怎么连", "h y", "SHEEPG_STORE SHEEPG_PUB"),
    )),
    ("treasure", "第二篇的寻宝主角组合", (
        ("第二篇里，蓟、美玲和“我”一起寻宝。你会先留意什么？",
         "三个人各自为什么想找|伙伴之间碰上同一线索怎样说话", "p o", "SHEEPG_PLAYER SHEEPG_STORE"),
        ("寻宝段落的对话变热闹了，你更想接着看哪边？",
         "看他们怎么理解眼下的新线索|看蓟和美玲如何相互搭话", "p o", "SHEEPG_PLAYER"),
        ("读完寻宝短篇，还空着一点时间。你会做什么？",
         "回头想清这一篇前后怎样扣上|接下一篇，看看换了什么日常", "p w", "SHEEPG_PLAYER SHEEPG_PUB"),
    )),
    ("baseball", "第三篇棒球的叙事角色", (
        ("第三篇写到棒球，纱雪以前还打过垒球。你先留意哪边？",
         "她过去的本事怎样被提起来|平常不在一块的人怎样聚到球场", "r o", "SHEEPG_PLAYER"),
        ("读到比赛开始时，你会把注意力放在哪？",
         "顺着赛况，看看故事怎样收束|看熟悉的人在球场边怎么说话", "q o", "SHEEPG_PLAYER"),
        ("这篇的球场段你已经读过。重读时你会先看什么？",
         "原来没注意的比赛气氛|纱雪被提到学校旧事时的变化", "a r", "SHEEPG_PLAYER"),
    )),
    ("stream", "实际第四篇直播话题与镜头表现", (
        ("第四篇出现歌舞伎町的直播主。你更想读哪部分？",
         "看镜头里的街区和原来有什么两样|看看蓟和美玲听见直播话题时怎么聊", "a o", "SHEEPG_STORE SHEEPG_PLAYER"),
        ("同一篇里，角色谈自己在直播里的形象。你先留意什么？",
         "看看熟人怎样在读者眼前换一面|看看街上的人怎样评价那个直播主", "r o", "SHEEPG_STORE SHEEPG_PLAYER"),
        ("想回看与直播有关的短篇，你最想重看哪一点？",
         "街区怎样变成镜头里的一幅画|两位熟悉角色一起说话的来回", "a o", "SHEEPG_PLAYER SHEEPG_STORE"),
    )),
    ("shuli", "淑丽霏的身份与家庭", (
        ("外传才读到淑丽霏。你更想先弄清什么？",
         "她为什么把父亲看得那么重|她对熟悉的人为什么看起来有点冷淡", "s p", "SHEEPG_STORE"),
        ("淑丽霏认识“我”过去的一段经历。你会在哪儿慢下来？",
         "读她如何回忆家庭里的事|读“我”对那段过去是什么态度", "o r", "SHEEPG_STORE"),
        ("书里介绍淑丽霏是大学生，也与前一代故事有关。你先跟哪边？",
         "跟她今天在街上遇到的人|先看看她父亲和旧人物的关系", "w p", "SHEEPG_STORE"),
    )),
    ("dining", "同一桌饭与普通人物交流", (
        ("有一篇里几个平时不凑一块的人坐下来吃饭。你先看什么？",
         "看他们熟了以后怎么说话|看这顿饭怎样改变这一篇的节奏", "o s", "SHEEPG_PLAYER"),
        ("想重读外传里轻点的一段，你会从哪里开始？",
         "从熟人坐在一起吃饭的时候|从寻宝组刚凑到一起的地方", "h w", "SHEEPG_PLAYER"),
        ("桌上故事读了一半，几个人的态度都变了点。你先留意谁？",
         "一直说话带刺却这回很平常的人|刚加入这桌、还不太熟的人", "f o", "SHEEPG_PLAYER SHEEPG_STORE"),
    )),
    ("reading", "实际配音与小段连读", (
        ("一句简中字看完，日语配音还没停。你在短篇里通常怎么读？",
         "等音调落下来再进下一句|先跟着字看前后的内容怎么连", "f s", "SHEEPG_PUB SHEEPG_STORE"),
        ("读到第二篇的寻宝谈话，漫画感强，想弄清谁在说。你怎么办？",
         "放慢，听几个人的声音|先看说话名字，把来回理清", "f p", "SHEEPG_PLAYER SHEEPG_PUB"),
        ("短篇末尾留了点余味，下一篇也能继续读。你想怎样接？",
         "停一会，记下这篇喜欢的一句|直接继续，看看换角色后的气氛", "h w", "SHEEPG_STORE SHEEPG_PUB"),
    )),
    ("evening", "不同普通段落的阅读安排", (
        ("有空读半小时，你最愿意把时间给什么？",
         "给寻宝那篇，看伙伴怎么搭话|给球场一篇，看纱雪不常见的一面", "o r", "SHEEPG_PLAYER"),
        ("一个晚上读了两篇，再往下遇到新面孔。你先做什么？",
         "留意新人跟谁熟悉|先看短篇开头把自己带到街上哪边", "o w", "SHEEPG_STORE SHEEPG_PLAYER"),
        ("蓟、美玲和淑丽霏的情节都留了印象。你下一次怎么安排重读？",
         "先找同组人物的对话|先挑自己印象最少的一篇补看", "o c", "SHEEPG_PLAYER SHEEPG_STORE"),
    )),
    ("daymemo", "角色们的额外日常", (
        ("回想外传的五篇，你最愿意提哪类小事？",
         "三个人一起寻宝时的插曲|几个熟人在一张桌子上吃饭", "w h", "SHEEPG_PLAYER"),
        ("说起歌舞伎町这次给你的印象，你先想到什么？",
         "短篇里常能看到熟人聚在一起|直播镜头给熟街区换了个角度", "o a", "SHEEPG_STORE SHEEPG_PLAYER"),
        ("想起球场一篇，你最容易记得哪点？",
         "纱雪原来也有打垒球的旧事|原来熟悉的人能在球场上相处", "r o", "SHEEPG_PLAYER"),
    )),
    ("povmemo", "外传新人物和旧人物的回忆", (
        ("新面孔里，你最想再看哪一个？",
         "淑丽霏，说到旧事时有两种态度|街上的直播主，把熟地方变成镜头里的东西", "s a", "SHEEPG_STORE"),
        ("提到“我”和蓟在外传里的关系，你最先记得哪类情节？",
         "两人做普通事时的轻松|和美玲三人一起寻宝时的相处", "h o", "SHEEPG_STORE SHEEPG_PLAYER"),
        ("如果说一个以前没留意过的角色印象，你会说谁？",
         "球场上显出另一面的纱雪|日常故事里容易认真起来的美玲", "r o", "SHEEPG_PLAYER SHEEPG_STORE"),
    )),
    ("formmemo", "回想五篇单元而非本体分支", (
        ("五篇读完，你更容易回想起哪种变化？",
         "同一帮人每回出现在不同日常里|每篇换个主题，整条街看起来也变了", "o w", "SHEEPG_STORE SHEEPG_PUB SHEEPG_PLAYER"),
        ("和同样玩过外传的人聊天，你先聊什么？",
         "五篇里哪篇让我想重看|同一个人物在哪篇最有意思", "c o", "SHEEPG_STORE SHEEPG_PLAYER"),
        ("如果保留一段阅读记忆，你更想留哪类？",
         "短篇结束前人物说的一句普通话|街景就在短篇里换了一个角度", "s a", "SHEEPG_STORE SHEEPG_PUB"),
    )),
    ("returnmemo", "下次翻读或再体验", (
        ("下次打开外传时，你想先重温哪边？",
         "看寻宝时三人起初的对话|看看直播那篇对街区的表现", "o a", "SHEEPG_PLAYER"),
        ("读完后想推荐给认识这群人物的人，你会先讲什么？",
         "他们在某篇里像熟朋友一样相处|一个小故事怎样换了原来熟悉的视角", "o s", "SHEEPG_STORE SHEEPG_PUB SHEEPG_PLAYER"),
        ("只想保留一段最轻松的内容，你会选什么？",
         "球场上的日常气氛|几个人围一桌吃饭的对白", "a h", "SHEEPG_PLAYER"),
    )),
]


PACKS = [pack(
    "restlesssheepgaidensteam", "失眠的羊与孤独的狼《外传》", ["steam-2947980"],
    "CLOCKUP / Shiravune 2024 年 12 月发行的 Windows 外传，独立于正篇和捆绑包。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("使用已核第二篇寻宝、第三篇球场、第四篇直播、日常饭桌和淑丽霏。选择题围绕观看、阅读、节奏和关注对象，不设未核的剧情分支。避开成人细节与现实犯罪动作。",),
)]
PACKS[0]['sources'] = SOURCES
