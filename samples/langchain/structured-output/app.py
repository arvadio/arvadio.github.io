import arvadio
from main import triage, present

arvadio.serve(triage, output_mapper=present, title="Ticket triage")
