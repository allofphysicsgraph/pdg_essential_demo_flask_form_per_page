#!/usr/bin/env python3
# Ben Payne
# Physics Derivation Graph
# https://allofphysics.com
# Creative Commons Attribution 4.0 International License
# https://creativecommons.org/licenses/by/4.0/

import random

from flask import Flask, render_template, request, redirect, url_for



# the following form content was in `model.py`
# https://github.com/hplgit/web4sciapps/blob/master/doc/src/web4sa/src-web4sa/apps/flask_apps/vib1/model.py
from wtforms import Form, TextField, SelectField, validators

class AddAnotherStep(Form):
    addStep    = SelectField(u'Add another step?', choices=[('y', 'yes'), 
                                                            ('n', 'no, produce file')])

class SelectInfRule(Form): # http://wtforms.simplecodes.com/docs/0.6.1/fields.html
    inference_rule    = SelectField(u'inference rule:', choices=[('multbothsidesby', 'multiply both sides by'), 
                                                                 ('simplify', 'simplify'), 
                                                                 ('dividebothsidesby', 'divide both sides by')])

# create dynamic fields
# https://groups.google.com/forum/#!topic/wtforms/cJl3aqzZieA
class InfRuleArguments(Form): # http://wtforms.simplecodes.com/docs/0.6.1/fields.html
    input_expression  = TextField(u'Input Expression', [validators.required()])
    feed              = TextField(u'Feed', [validators.required()])
    output_expression = TextField(u'Output Expression', [validators.required()])




def arg_count(inference_rule):
    # these should be determined based on string match in CSV file
    num_input=2
    num_feed=1
    num_output=1
    return num_input,num_feed,num_output

web_app = Flask(__name__)

# https://github.com/hplgit/web4sciapps/blob/master/doc/src/web4sa/src-web4sa/apps/flask_apps/vib1/controller.py


app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    form = AddAnotherStep(request.form)
    if request.method == 'POST' and form.validate():
#         print form.addStep.data
        if (form.addStep.data=='y'):
            return redirect(url_for('choose_inf_rule'))
    return render_template('view_current_derivation.html', form=form)

@app.route('/choose_inf_rule_for_this_step.html', methods=['GET', 'POST'])
def choose_inf_rule():
    form = SelectInfRule(request.form)
    if request.method == 'POST' and form.validate():
        this_infrule=form.inference_rule.data
#         print this_infrule
        return redirect(url_for('provide_arguments_for_this_infrule', infrule=this_infrule))
    return render_template('choose_inf_rule_for_this_step.html', form=form)
    
@app.route('/provide_arguments_for_this_infrule.html', methods=['GET', 'POST'])
def provide_arguments_for_this_infrule():
    this_infrule=infrule=request.args.get('infrule')
    form = InfRuleArguments(request.form)
    if request.method == 'POST' and form.validate():
#         this_step=
        return redirect(url_for('index'))
    return render_template('provide_arguments_for_this_infrule.html', form=form, infrule=this_infrule)



if __name__ == '__main__':
    web_app.run(debug=True, host="0.0.0.0")

