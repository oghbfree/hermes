import os, json, urllib.request
os.environ['FB_CDP_URL']='http://127.0.0.1:9222'
import cdp_harness
C=cdp_harness.CDPHarness()
res=C.eval("""(function(){
  var c=document.cookie;
  var has=function(n){return c.indexOf(n+'=')>=0};
  return JSON.stringify({c_user:has('c_user'),i_user:has('i_user'),xs:has('xs'),len:c.length});
})()""")
print('COOKIE_PROBE', res)
C.close()
