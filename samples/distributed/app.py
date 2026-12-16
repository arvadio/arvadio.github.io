from time import sleep
import arvadio

def report(topic):
    for part in ["Reading ", topic, "… ", "Report ready."]:
        sleep(0.5)
        yield part

arvadio.serve(report, share=False, storage="reports.sqlite")
