def exchange(body=None):
    need(controller is not None and body is not None,'no authority')
    return controller.request(body)
