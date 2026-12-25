# hang.sh tags... : clean base -> trim -> photo boards -> credits -> build
R=/home/user/agent-poc-project; git -C $R show b347525:malad/buildings.json > $R/malad/buildings.json; git -C $R show b347525:malad/places.json > $R/malad/places.json; python3 trim.py; python3 survapply.py; python3 clipfly.py; python3 photo.py $@ 2>&1 | tail -3; python3 cred.py | tail -c 200; bash chk.sh | tail -1
