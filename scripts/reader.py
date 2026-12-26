"""Page sharing uses the live page address, without tracking, external widgets or API keys."""
from html import escape as e
from regional_designs import PHOTOS

BASE='https://matthewgtr.github.io/malaysia-home-guides/'
def social(r,path,photo,article):
    url=BASE+r['slug']+'/'+path
    x=PHOTOS[r['slug']][next((a['photoKey'] for a in r['reports'] if a['slug']==photo), 'new' if photo==r['insight']['slug'] else photo)]
    meta={'og:site_name':r['publication'],'og:locale':'en_MY','og:type':'article' if article else 'website','og:url':url,
          'og:image':BASE+r['slug']+'/assets/'+x['file'],'og:image:alt':'Regional scene · '+x['caption']+' · '+x['author']+' · '+x['license']}
    return ''.join(f'<meta property="{k}" content="{e(v,quote=True)}">' for k,v in meta.items())+'<meta name="twitter:card" content="summary_large_image">'

SHARE='''<div class="send" hidden>
<button type="button" class="clip"><svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10 13a5 5 0 0 0 7 .5l4-4a5 5 0 0 0-7-7l-2 2M14 11a5 5 0 0 0-7-.5l-4 4a5 5 0 0 0 7 7l2-2"/></svg>Copy link</button>
<button class="device" type="button" hidden>Share story</button><span role="status"></span>
<input hidden readonly aria-label="Story link">
<script>
(()=>{
 const el=document.currentScript.parentElement, clip=el.querySelector('.clip'), device=el.querySelector('.device'), msg=el.querySelector('[role=status]'), link=el.querySelector('input');
 const url=location.href.split('#')[0], title=document.querySelector('h1').textContent;
 async function copy(){
   try{await navigator.clipboard.writeText(url); msg.textContent="Link copied";link.hidden=true}
   catch{link.value=url;link.hidden=false;link.focus();link.select();msg.textContent="Select and copy this link"}
 }
 if(typeof navigator.share==='function'){
   device.hidden=false;device.onclick=async()=>{try{await navigator.share({title,url})}catch(err){if(err.name!=="AbortError")await copy()}};
 }
 el.hidden=false;clip.onclick=copy;
})();
</script></div>'''

# These scenarios mirror worked examples in the article. No prices are taken from listings.
EXAMPLES={
    'choosing-a-home-johor':(
        'Would the cheaper room still save money?',
        'Compare a room in Kulai with one near Bukit Chagar. Enter the extra cost of each late trip after the last shuttle.',
        [('Rent saved per month (RM)',300,100000),('Late trips per month',10,31),('Extra per trip (RM)',30,10000)],
        'The RTS fare is common to both locations. This example isolates the late journeys and excludes other commuting costs.'),
    'first-home-search-kuala-lumpur':(
        'How much time does the detour take?',
        'Use the extra minutes in one direction. This example assumes the same detour on the way home.',
        [('Extra minutes each way',6,600),('Return trips per month',20,100)],
        'These are illustrative times. The Semantan report did not measure the delay.'),
    'kampung-manis':(
        'What would temporary housing cost?',
        'For an eligible household, compare rent with the reported RM700 monthly contribution. Select how long you would rent, then how many of those months would be covered.',
        [('Monthly rent (RM)',950,100000),('Months renting',24,120),('Months covered',24,120)],
        'Illustration only. Actual rent and the assistance period may vary. Excludes deposits, moving costs and utilities.')
}

def example(a):
    slug=a['slug']
    if slug not in EXAMPLES:return ''
    title,description,fields,note=EXAMPLES[slug]
    controls=''.join(f'<label>{e(label)}<input type="number" inputmode="numeric" value="{v}" min="0" max="{limit}" step="1" required></label>' for label,v,limit in fields)
    return f'''<section class="example" hidden><span class="rubric">Try your own numbers</span><h2>{e(title)}</h2>
    <div>{e(description)}</div><div class="figures">{controls}</div><output aria-live="polite"></output><small>{e(note)}</small>
    <script>
    (()=>{{
      const root=document.currentScript.parentElement, inputs=[...root.querySelectorAll('input')],out=root.querySelector('output');
      const rm=n=>'RM'+Math.abs(n).toLocaleString('en-GB');
      function calc(){{
        const [a,b,c]=inputs.map(el=>el.valueAsNumber),bad=inputs.find(el=>!el.validity.valid);
        if(bad){{out.textContent='Enter a whole number between 0 and '+bad.max+'.';return}}
        switch('{slug}'){{
        case 'choosing-a-home-johor':{{
          const net=a-b*c;
          out.textContent=net===0?'The extra trips use up the entire rent saving.':(net>0?rm(net)+' left in monthly savings.':rm(net)+' more per month to live in Kulai.');
          break;
        }}
        case 'first-home-search-kuala-lumpur':{{
          let m=a*b*2;
          out.textContent=Math.floor(m/60)+' hr '+(m%60)+' min extra per month.';break;
        }}
        case 'kampung-manis':
          if(c>b){{out.textContent='Covered months cannot exceed months renting.';return}}
          out.textContent=rm(a*(b-c)+Math.max(0,a-700)*c)+' in rent to cover over '+b+(b===1?' month.':' months.');break;
        }}
      }}
      inputs.forEach(el=>el.addEventListener('input',calc));calc();root.hidden=false;
    }})();
    </script></section>'''
