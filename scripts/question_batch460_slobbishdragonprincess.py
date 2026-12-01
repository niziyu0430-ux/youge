"""《龍姬混～日子》明确定为 2021 Steam Windows 首作。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("DRAPRI_STORE", "Steam 中文 PC 本体",
           "https://store.steampowered.com/app/1469910/Slobbish_Dragon_Princess/?l=tchinese",
           "official_store", "繁中本体名、语言、日语语音、CG 鉴赏、OP 影片、收藏台词"),
    source("DRAPRI_STORY", "Sekai Project 正篇简介",
           "https://sekaiproject.com/products/slobbish-dragon-princess/",
           "official_product", "武的旧道场、隔壁铃夏、路边小春、龙族出场和大小镇的生活"),
    source("DRAPRI_HARU", "Whirlpool 首篇小春设定",
           "https://whirlpool.co.jp/drapri/character/",
           "official_product", "幼龙觉醒、看相扑、点心铺的馒头、冰和汉堡、悠哉日常"),
    source("DRAPRI_TAKERU", "Whirlpool 首篇宫本武设定",
           "https://whirlpool.co.jp/drapri/character/chara05.php",
           "official_product", "主人公、家里的道场没人拜师、与父亲同住，小春的引受人"),
    source("DRAPRI_SUZUKA", "Whirlpool 首篇铃夏设定",
           "https://whirlpool.co.jp/drapri/character/chara02.php",
           "official_product", "武的童年邻居、点心铺，操心早期两人的日常"),
    source("DRAPRI_DRAMI", "Whirlpool 首篇其他龙族角色",
           "https://whirlpool.co.jp/drapri/character/chara03.php",
           "official_product", "武称其哆啦美，后自称轰龙，关心小春的龙族"),
    source("DRAPRI_AKINO", "Whirlpool 首篇秋乃设定",
           "https://whirlpool.co.jp/drapri/character/chara04.php",
           "official_product", "和菓子一之濑店主、铃夏母亲、从小认识武"),
    source("DRAPRI_OP", "Whirlpool 正篇片头",
           "https://www.youtube.com/watch?v=c4vWWKW3-j8",
           "official_trailer", "实际正篇发行片头、日语歌曲和普通场景演出"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("neighborhood", "一之濑和道场开场的阅读重点", (
        ("武住在旧道场，隔壁就是铃夏家的点心铺。开头你先想看什么？",
         "她路过时怎样照看这个老邻居|他白天在没人拜师的道场怎么过", "o r", "DRAPRI_STORY DRAPRI_TAKERU"),
        ("铃夏从小就认识武，平时也照看他。读到她出场时你先留意什么？",
         "看她怎么跟武说话|看他们为什么熟到这个地步", "o s", "DRAPRI_STORY DRAPRI_SUZUKA"),
        ("武还是拿修行当理由不去工作。你读这里会先想看什么？",
         "他在无人的道场怎么把一天过完|隔壁点心铺会怎么接他的说法", "r o", "DRAPRI_TAKERU DRAPRI_STORY"),
    )),
    ("littleharu", "路边小龙、起名和开始一起生活", (
        ("武捡到像蜥蜴的小龙，铃夏拦住了他。读到这儿，你最想接着看什么？",
         "看他们怎么给小龙安顿下来|看看铃夏为什么一开始就反对", "h o", "DRAPRI_STORY"),
        ("小龙有了“小春”这个名字，你会停一下留意什么？",
         "看武态度什么时候开始软下来|看小春从那天起怎么在道场生活", "o s", "DRAPRI_STORY DRAPRI_HARU"),
        ("小春刚被带进武的日常。你更想追哪处变化？",
         "看武原先不变的日程哪里变了|看小春第一次见邻居的样子", "y o", "DRAPRI_STORY DRAPRI_HARU"),
    )),
    ("sweetshop", "本篇真实和菓子店与邻居", (
        ("小春惦记着一之濑家的馒头。你会怎样读这一段？",
         "专心看小春对点心有多在意|多看看在铺子里的铃夏和秋乃", "h o", "DRAPRI_HARU DRAPRI_AKINO"),
        ("秋乃从小就认识武，也一直经营着点心铺。你先留意哪边？",
         "看秋乃怎么看着武变成现在这样|看这家铺子怎样接住突然多出来的小春", "s h", "DRAPRI_AKINO DRAPRI_STORY"),
        ("读到铃夏与妈妈在点心铺里说话，你最想留意什么？",
         "听她们熟悉的说话方式|看看铺子里的日常怎样画出来", "o a", "DRAPRI_SUZUKA DRAPRI_AKINO"),
    )),
    ("awaken", "小春亮明龙族身份", (
        ("小春突然变身，开口劝龙族。你会在哪放慢阅读？",
         "在大家认出她身份的那一刻|在小春说服族人时，留心她怎么讲", "a s", "DRAPRI_STORY DRAPRI_HARU"),
        ("发现小春是龙族公主后，你最想先弄清什么？",
         "她怎么已经和武住在同一个道场|她为什么对自己的身份这么坦然", "p r", "DRAPRI_STORY DRAPRI_HARU"),
        ("从普通道场切到龙族出现的一幕，你先读哪面？",
         "跟着小春，看这场风波如何收尾|留意铃夏看到变化的反应", "s o", "DRAPRI_STORY DRAPRI_SUZUKA"),
    )),
    ("lazyday", "回到散漫日常以后", (
        ("风波结束，小春还是回道场一起闲着。你想再看一会什么？",
         "看她和武按自己步调过日常|看看铃夏会为两人在哪件事上着急", "h o", "DRAPRI_STORY DRAPRI_HARU"),
        ("小春爱吃一之濑的点心，也会看相扑消磨时间。你更想看哪段？",
         "留意她怎么就喜欢上镇上的小食|看她闲下来会对哪种普通事感兴趣", "h w", "DRAPRI_HARU"),
        ("镇上还能看到其他的龙。下一页你希望去到哪？",
         "去街上看龙怎么融入小镇|留在道场，看小春把日子过成什么样", "w h", "DRAPRI_STORY DRAPRI_HARU"),
    )),
    ("handle", "普通人物的语气和新添的麻烦", (
        ("铃夏看两人一点也不急，自己却很操心。你更想留意谁？",
         "看她怎样劝这个老邻居|看小春为什么一点没改变生活节奏", "o r", "DRAPRI_STORY DRAPRI_SUZUKA DRAPRI_HARU"),
        ("自称轰龙的那位来找小春，你先读哪层？",
         "留意她对公主称呼有什么讲究|看看她跑到小镇又带来什么插曲", "p w", "DRAPRI_DRAMI DRAPRI_HARU"),
        ("小春从道场到点心铺都显得很自在。你会看哪里？",
         "看语言和态度什么时候像一位公主|看她什么时候和普通邻居没两样", "r o", "DRAPRI_HARU DRAPRI_AKINO"),
    )),
    ("extras", "游戏内鉴赏界面", (
        ("解锁鉴赏后，你会先打开哪类内容？",
         "找几张最喜欢的普通场景图|回看片头动画|听自己收藏的对白", "a s f", "DRAPRI_STORE"),
        ("只剩几分钟，你想从鉴赏里重温哪项？",
         "找一张旧道场相关的普通场景图|回听一条铃夏的收藏对白", "a o", "DRAPRI_STORE DRAPRI_SUZUKA"),
        ("想和朋友解释这作的味道，你先回看什么？",
         "鉴赏里的片头画面|自己收藏的日常对白", "a f", "DRAPRI_STORE DRAPRI_OP"),
    )),
    ("voices", "播放和关注的位置", (
        ("读到小春变身前后，你想听清什么？",
         "听她两种样子下的声线|听同一句对话里旁人怎么接", "a o", "DRAPRI_STORE DRAPRI_HARU"),
        ("铃夏在店里说了句熟悉的话，你会怎么读？",
         "等日语配音说完才继续|先顺着中文字幕继续看下文", "f q", "DRAPRI_STORE DRAPRI_SUZUKA"),
        ("如果想收藏一句台词，你会挑什么？",
         "小春介绍自己时的口气|铃夏像平常一样说武的那句", "r o", "DRAPRI_STORE DRAPRI_STORY DRAPRI_SUZUKA"),
    )),
    ("ritualmemo", "点心和道场的回忆", (
        ("讲起这款游戏，你先想起哪处？",
         "武那间旧道场|铃夏一家开的点心铺", "r h", "DRAPRI_STORY DRAPRI_TAKERU DRAPRI_AKINO"),
        ("回想都谁把小春当作街坊，你会先想到什么？",
         "秋乃听说家里又多一个人的反应|武和小春越来越像一对闲邻居", "o h", "DRAPRI_AKINO DRAPRI_HARU"),
        ("小说里哪种小事最容易让你记住小春？",
         "对馒头一直惦记着|没事就看相扑放松", "h a", "DRAPRI_HARU"),
    )),
    ("transformationmemo", "主线转折回忆", (
        ("回想小春变成龙姬的那幕，哪点最先浮现？",
         "路边的小龙原来有另一层身份|她开口后改变了整个小镇的处境", "p s", "DRAPRI_STORY DRAPRI_HARU"),
        ("从捡到小龙读到外来龙族出现，你会跟人讲哪件事？",
         "武怎么习惯了道场里有小春|原本的生活怎样一下被打断", "h s", "DRAPRI_STORY"),
        ("小春亮明身份以后，你最记得什么？",
         "铃夏还在为道场那两人操心|变过样子的小春仍和过去一样闲", "o r", "DRAPRI_STORY DRAPRI_SUZUKA DRAPRI_HARU"),
    )),
    ("retold", "本篇关系与小镇的新日常", (
        ("读完回想最有意思的关系，你挑哪条？",
         "铃夏这个老邻居总能劝住武|小春不在乎身份，也乐意和他一起闲着", "o h", "DRAPRI_STORY DRAPRI_SUZUKA DRAPRI_HARU"),
        ("小镇偶尔还能看见龙。你最想继续读哪类日常？",
         "新来的龙在店里会碰到什么|旧道场的人以后还怎么一起过", "w h", "DRAPRI_STORY DRAPRI_AKINO"),
        ("要从三个人里选一位最想再听说话的，你选谁？",
         "能把古怪生活过成平常的小春|总比他们紧张一点的铃夏", "r o", "DRAPRI_STORY DRAPRI_HARU DRAPRI_SUZUKA"),
    )),
    ("media", "美术和收藏记录的回忆", (
        ("本篇收尾时，你最想留着哪种回忆？",
         "小龙后来变成公主的画面|几句自己收藏的日语对白", "a f", "DRAPRI_STORY DRAPRI_STORE"),
        ("如果只翻一种鉴赏内容，你会开哪项？",
         "再看一遍片头的演出|再听一遍自己喜欢的普通台词", "a f", "DRAPRI_STORE DRAPRI_OP"),
        ("下次想起这款，哪点会让你再开一回？",
         "想回到点心铺看松散的日常|想找回道场开头那段变化", "h s", "DRAPRI_STORY DRAPRI_AKINO DRAPRI_TAKERU"),
    )),
]


PACKS = [pack(
    "slobbishdragonprincesssteam", "龍姬混～日子", ["steam-1469910"],
    "Whirlpool / Sekai Project Windows PC，2021 年 1 月的独立正篇。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("线性阅读体验，收录行动选择为阅读、听取、换当前关注、鉴赏和回忆。只取已发 PC 本体的普通奇幻日常，系列续篇有自己的产品条目。",),
)]
PACKS[0]['sources'] = SOURCES
