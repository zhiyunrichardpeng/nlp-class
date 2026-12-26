---
layout: default
img: artsrouni
img_link: http://www.hutchinsweb.me.uk/IJT-2004.pdf
caption: "Georges Artsrouni's mechanical brain, a translation device patented in 1933 in France."
title: Schedule
active_tab: syllabus
---

## Schedule ({{ site.semester }} — {{ site.course_section }})

Lectures meet in **{{ site.lecture_location }}** on **Tuesdays (1:30 PM – 2:20 PM)** and **Thursdays (12:30 PM – 2:20 PM)** from **Jan 5 – Apr 12, 2027** (Reading Break: **Feb 15–21, 2027**; Exam Period: **Apr 14–26, 2027**). Exact slides, quiz links, and assignment deadlines are managed on [{{ site.platform }}]({{ site.canvas }}).

### Course Recordings ({{ site.course_code }} — {{ site.semester }})
* **Canvas / SFU Stream**: TBD (Spring 2027)
* **YouTube / BiliBili**: TBD (Spring 2027; reference recordings from Fall 2026 are available via the instructor's channels)

<style type="text/css">
    .bs-example{
        margin: 20px;
    }
</style>

<div class="bs-example">
    <div class="panel-group" id="accordion">
        <table>
        <thead><tr>
          <th>Week</th>
          <th>Dates</th>
          <th>Topic</th>
          <th>Assignments &amp; Project</th>
          <th>Readings and Resources</th>
        </tr></thead>
        <tbody>
        {% for week in site.data.schedule %}
          <tr>
          {% assign nrows = week.dates.size | plus: 1 %}
          <td colspan='1' rowspan="{{nrows}}"><b>{{ week.num }}</b></td>
          </tr>
          {% for date in week.dates %}
            <tr {% if date.noclass %}class="noclass"{% endif %}>
              <td>{{ date.date }}</td>
              <td>
                {% if date.noclass %}
                  No class — {{ date.title }}
                {% elsif date.title or date.tutorial != null %}
                  {% if date.title %}
                    {% if date.recorded %}
                      Recorded
                    {% endif %}
                    {% if date.speaker %}
                      Guest Lecture by <a href="{{date.speaker.url}}">{{date.speaker.name}}</a>: {{ date.title }} <br/>
                    {% else %}
                      Lecture: {{ date.title }} <br/>
                    {% endif %}
                    {% if date.leclinks %}
                      {% for link in date.leclinks %}
                        [<a href="{{link.url}}">{{link.name}}</a>]
                      {% endfor %}
                      <br/>
                    {% endif %}
                    {% if date.talks %}
                      {% for talk in date.talks %}
                        {% if talk.url %}
                          <a href="{{talk.url}}">{{talk.name}}</a>
                        {% else %}
                          {{talk.name}}
                        {% endif %}
                        {% if talk.speakerUrl %}
                          (<a href="{{talk.speakerUrl}}">{{talk.speaker}}</a>)
                        {% else %}
                          ({{talk.speaker}})
                        {% endif %}
                        <br/>
                      {% endfor %}
                    {% endif %}
                  {% endif %}
                  {% if date.tutorial != null %}
                    Tutorial (optional): {{ site.tutorials[date.tutorial].title }}<br/>
                    {% if date.tutlinks %}
                      {% for link in date.tutlinks %}
                        [<a href="{{link.url}}">{{link.name}}</a>]
                      {% endfor %}
                      <br/>
                    {% endif %}
                  {% endif %}
                {% endif %}
              </td>
              <td>
                {% if date.hwout_id %}
                  {% assign hw_out = site.programming_homeworks | where: "id", date.hwout_id | first %}
                  {% if hw_out and hw_out.enabled %}
                    Out: <a href="{{site.baseurl}}/{{ hw_out.page }}">{{ hw_out.label }} ({{ hw_out.title }})</a><br/>
                  {% endif %}
                {% endif %}
                {% if date.hwdue_id %}
                  {% assign hw_due = site.programming_homeworks | where: "id", date.hwdue_id | first %}
                  {% if hw_due and hw_due.enabled %}
                    Due: <a href="{{site.baseurl}}/{{ hw_due.page }}">{{ hw_due.label }} ({{ hw_due.title }})</a><br/>
                  {% endif %}
                {% endif %}
                {% if date.quiz %}
                  {{ date.quiz }}<br/>
                {% endif %}
                {% if date.project %}
                  {{ date.project }}<br/>
                {% endif %}
              </td>
              {% if date.skipread %}
              {% else %}
                {% if date.keepread %}
                  {% assign keepread = date.keepread %}
                {% else %}
                  {% assign keepread = 1 %}
                {% endif %}
              <td rowspan="{{ keepread }}">
                {% if date.lecture %}
                  {% assign lectures = site.data.syllabus | where: "tag", date.lecture %}
                  {% for lecture in lectures %}
                      <ul>
                      {% if date.readings %}
                         {% assign readings = lecture.readings | where: "tag", date.readings[0] %}
                      {% else %}
                         {% assign readings = lecture.readings %}
                      {% endif %}
                      {% for link in readings %}
                        <li>
                        {% if link.optional %}
                          (optional)
                        {% endif %}
                        {% if link.abbr %}
                          <a href="{{ link.url }}">{{ link.title }}</a>
                        {% else %}
                          <a href="{{ link.url }}">{{ link.title }}</a>.
                          {% if link.author %}
                              {{ link.author }}.
                          {% endif %}
                        {% endif %}
                        {% if link.citation %}
                            {{ link.citation }}.
                        {% endif %}
                        {% if link.video %}
                            <a href="{{ link.video }}"><span class="glyphicon glyphicon-film"></span></a>
                        {% endif %}
                        {% if link.download %}
                            <a href="{{ link.download }}"><span class="glyphicon glyphicon-save"> </span></a>
                        {% endif %}
                        </li>
                      {% endfor %}
                      </ul>
                  {% endfor %}
                {% endif %}
              </td>
              {% endif %}
            </tr>
          {% endfor %}
        {% endfor %}
        </tbody>
        </table>
    </div>
</div>
