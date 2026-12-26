# lim.pl seconds command… : stops a test after a while with TERM, so that Playwright closes its browser as well (a plain alarm leaves it running)
$n=shift;$p=fork;if(!$p){exec @ARGV}$SIG{ALRM}=sub{print "TIME UP\n";kill 'TERM',$p};alarm $n;1 while waitpid($p,0)<0&&$!{EINTR};
