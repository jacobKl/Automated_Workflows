"""These functions run, but their decisions need repair. Read SCHEMA_CONTRACT.md."""

def classify_member(context):
    if context['active_attempt']:
        return {'state':'unresolved','reason':'Execution is still recorded as active'}

    if context['verified_result']:
        return {'state':'complete', 'reason':'Output verified'}

    if context['validation_error']:
        return {'state': 'failed', 'reason':'Validation error'}

    if context['missing_inputs']:
        return {'state':'blocked','reason':'Input missing'}

    if context['attempts_used'] >= context['max_attempts']:
        return {'state':'failed','reason':'Attempt budget exhausted'}

    if context['last_attempt'] and context['last_attempt']['status'] == 'failed':
        return {'state':'failed', 'reason':'Last attempt failed'}

    return {'state':'ready','reason':'Try the job'}

def verify_result(member,evidence):
    if member['request_id'] != evidence['request_id']:
        return False

    if not 'sha256' in evidence or not 'actual_sha256' in evidence:
        return False

    if evidence['sha256'] != evidence['actual_sha256']:
        return False

    if evidence['size_bytes'] != evidence['actual_size_bytes']:
        return False

    if not evidence['catalogue_link_verified']:
        return False

    if not evidence['grid_verified']:
        return False

    if not evidence['provenance_verified']:
        return False

    if not evidence['attempt_id']:
        return False

    if not bool(evidence.get('artifact_id')):
        return False
    
    return True

def summarize_batch(rows):
    inorder = sorted(rows, key=lambda x: x['observation_id'])

    counts={s:0 for s in ('ready','complete','blocked','unresolved','failed','unobserved')}
    members={s:[] for s in counts}

    members_statuses = {}
    
    for row in inorder:
        members_statuses[row['member_id']] = row['state']
    
    for k,v in members_statuses.items():
        s = 'unobserved' if not v else v 
        counts[s] += 1
        members[s].append(k)

    return {'expected':sum(counts.values()),'counts':counts,'members':members}
